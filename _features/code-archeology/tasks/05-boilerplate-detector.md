# Task 05: Boilerplate (Jaccard) Detector

## Background

Find template-like files via Jaccard similarity on line sets. Similarity > 0.7 indicates template pattern. Depends on task 01.

## This Task

1. **TDD:** Create `tests/test_boilerplate.py` first:
   - Test: two nearly identical files (e.g. 80% same lines) → similarity >= 0.7, in result
   - Test: two completely different files → similarity < 0.7, excluded
   - Test: threshold parameter works (e.g. 0.5 vs 0.9)

2. Implement `src/code_patterns/detectors/boilerplate.py`:
   - `analyze_boilerplate(directory: Path, threshold: float = 0.7) -> list[tuple[str, str, float]]`
   - For each `.py` file pair, load non-empty stripped lines as sets
   - Jaccard: `|A∩B| / |A∪B|`
   - Return `[(file_a, file_b, sim), ...]` where `sim >= threshold`

## Testing Needed

- Unit tests pass
- Ruff clean
