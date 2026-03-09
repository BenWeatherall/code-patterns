"""Snippet clone detector: token-based Winnowing fingerprinting."""

import re
from pathlib import Path

from pygments import lex
from pygments.lexers import PythonLexer

from code_patterns.models import SnippetClone, SnippetCloneResult

BASE = 31
MOD = (1 << 61) - 1


def _normalize_token_value(value: str) -> str:
    """Strip and collapse whitespace to single space."""
    s = value.strip()
    s = re.sub(r"\s+", " ", s)
    return s


def _token_type_to_string(tok_type) -> str:
    """Convert Pygments token type to string (e.g. Token.Keyword -> 'Keyword')."""
    return str(tok_type).replace("Token.", "")


def _tokenize_with_positions(source: str) -> list[tuple[str, int, int, str]]:
    """Return (value, start_char, end_char, token_type) for each token."""
    output: list[tuple[str, int, int, str]] = []
    pos = 0
    for tok_type, value in lex(source, PythonLexer()):
        normalized = _normalize_token_value(value)
        if not normalized:
            continue
        idx = source.find(value, pos)
        if idx >= 0:
            start, end = idx, idx + len(value)
            pos = end
        else:
            start, end = pos, pos + len(value)
            pos = end
        type_str = _token_type_to_string(tok_type)
        output.append((normalized, start, end, type_str))
    return output


def tokenize_python(source: str) -> list[str]:
    """Tokenize Python source into normalized token sequence."""
    return [v for v, _, _, _ in _tokenize_with_positions(source)]


def _hash_kgram(tokens: list[str], start: int, k: int) -> int:
    """Polynomial hash for tokens[start:start+k]."""
    h = 0
    for i in range(start, min(start + k, len(tokens))):
        h = (h * BASE + hash(tokens[i]) % MOD) % MOD
    return h


def winnow(tokens: list[str], k: int, w: int) -> list[tuple[int, int, int]]:
    """
    Winnowing: select min hash per window (rightmost on ties).

    Returns (hash, start_idx, end_idx) per fingerprint.
    """
    if len(tokens) < k:
        return []
    n = len(tokens) - k + 1
    hashes = [(_hash_kgram(tokens, i, k), i) for i in range(n)]
    result: list[tuple[int, int, int]] = []
    for i in range(n - w + 1):
        window = hashes[i : i + w]
        min_hash = min(h for h, _ in window)
        # Rightmost on ties
        best_idx = -1
        for j in range(len(window) - 1, -1, -1):
            if window[j][0] == min_hash:
                best_idx = i + j
                break
        start_idx = hashes[best_idx][1]
        end_idx = start_idx + k - 1
        fp = (min_hash, start_idx, end_idx)
        if not result or result[-1][0] != min_hash or result[-1][2] != start_idx - 1:
            result.append(fp)
    return result


def _classify_clone(
    positioned: list[tuple[str, int, int, str]],
    start_idx: int,
    end_idx: int,
) -> str:
    """Classify k-gram span by token-type distribution. Returns category."""
    slice_tokens = positioned[start_idx : end_idx + 1]
    if not slice_tokens:
        return "BEHAVIORAL"
    total = len(slice_tokens)
    counts: dict[str, int] = {}
    for _, _, _, tok_type in slice_tokens:
        counts[tok_type] = counts.get(tok_type, 0) + 1

    string_count = sum(c for t, c in counts.items() if "Literal.String" in t)
    if string_count / total > 0.5:
        return "STRING_LITERAL"

    ns_count = sum(c for t, c in counts.items() if "Keyword.Namespace" in t)
    name_count = sum(c for t, c in counts.items() if t == "Name")
    if ns_count > 0 and (ns_count + name_count) / total > 0.4:
        return "IMPORT"

    builtin_count = sum(c for t, c in counts.items() if "Name.Builtin" in t)
    if builtin_count / total > 0.5:
        return "TYPE_ANNOTATION"

    return "BEHAVIORAL"


def _token_index_to_line(
    source: str, token_positions: list[tuple[int, int]]
) -> list[tuple[int, int]]:
    """Map (start_char, end_char) to (start_line, end_line). 1-based."""
    lines = source.splitlines()
    boundaries: list[int] = [0]
    for line in lines:
        boundaries.append(boundaries[-1] + len(line) + 1)  # +1 for newline

    def char_to_line(char_idx: int) -> int:
        for i in range(1, len(boundaries)):
            if char_idx < boundaries[i]:
                return i
        return len(boundaries)

    return [
        (char_to_line(s), char_to_line(e))
        for s, e in token_positions
    ]


def analyze_snippet_clones(
    directory: Path,
    k: int = 5,
    w: int = 4,
    min_overlap: int = 1,
    exclude_imports: bool = False,
    exclude_strings: bool = False,
) -> SnippetCloneResult:
    """
    Find repeated code snippets across .py files using Winnowing.

    Walks directory recursively. Returns SnippetCloneResult with clone sets
    grouped by shared fingerprint. Each clone has a category (IMPORT,
    STRING_LITERAL, TYPE_ANNOTATION, BEHAVIORAL). Use exclude_imports and
    exclude_strings to filter low-value clones.
    """
    paths = list(directory.rglob("*.py"))
    index: dict[int, list[tuple[str, int, int, str, int, int]]] = {}
    positioned_cache: dict[str, list[tuple[str, int, int, str]]] = {}

    for path in paths:
        try:
            source = path.read_text(encoding="utf-8", errors="replace")
        except (OSError, UnicodeDecodeError):
            continue
        rel_path = str(path.relative_to(directory)).replace("\\", "/")
        positioned = _tokenize_with_positions(source)
        positioned_cache[rel_path] = positioned
        tokens = [v for v, _, _, _ in positioned]
        if len(tokens) < k:
            continue
        fingerprints = winnow(tokens, k, w)
        for h, start_idx, end_idx in fingerprints:
            start_char = positioned[start_idx][1]
            end_char = positioned[end_idx][2]
            line_pairs = _token_index_to_line(source, [(start_char, end_char)])
            start_line, end_line = line_pairs[0]
            preview_tokens = tokens[start_idx : end_idx + 1]
            preview = " ".join(preview_tokens)[:80]
            if h not in index:
                index[h] = []
            index[h].append(
                (rel_path, start_line, end_line, preview, start_idx, end_idx)
            )

    clones: list[SnippetClone] = []
    for h, occurrences in index.items():
        files_set = {(f, sl, el) for f, sl, el, _, _, _ in occurrences}
        if len({f for f, _, _ in files_set}) < 2:
            continue
        if len(occurrences) < min_overlap:
            continue
        rel_path, start_line, end_line, preview, start_idx, end_idx = occurrences[0]
        positioned = positioned_cache[rel_path]
        category = _classify_clone(positioned, start_idx, end_idx)
        if exclude_imports and category == "IMPORT":
            continue
        if exclude_strings and category == "STRING_LITERAL":
            continue
        files = tuple(sorted(files_set))
        clones.append(
            SnippetClone(
                fingerprint_hash=h,
                files=files,
                snippet_preview=preview,
                category=category,
            )
        )

    return SnippetCloneResult(clones=tuple(clones))
