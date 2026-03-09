This is a sophisticated breakdown of your system's current limitations. You have effectively hit the "Semantic Wall": your current detectors find **identities** (exact matches), but the patterns you've identified are **similarities** (structural or conceptual matches).

To bridge these gaps, you need to move from basic AST comparisons to **Canonicalized Structural Analysis** and **Token-based Subsequence Matching**.

---

## 1. Structural Similarity & Clone Detection (Gaps 1, 3, 5)

These gaps involve "Type-2" (renamed variables/functions) and "Type-3" (added/deleted statements) code clones.

### Recommended Algorithms: AST Hash / Canonicalization

Instead of comparing raw ASTs, "blind" the AST by replacing specific names with generic placeholders.

* **The Process:** Replace all `Name` nodes with `ID`, all `Attribute` calls with `ATTR`, and then generate a hash of the resulting tree. Functions with different names but identical logic (Gap 3) will produce the same hash.
* **Library:** **`LibCST`**. Unlike the built-in `ast` module, `LibCST` produces a Concrete Syntax Tree that is easier to manipulate and "neutralize" for comparison while preserving structural metadata.

### Recommended Algorithm: Frequent Subtree Mining (FSM)

For Gap 5 (Function Templates), use FSM to find the largest common subgraphs across your codebase.

* **Library:** **`gSpan`** (implemented in various Python packages like `grakel`). By treating function ASTs as graphs, you can find recurring patterns like `rglob -> parse -> walk` regardless of the variable names used.

---

## 2. Granular Snippet Detection (Gap 6, 7)

Your Jaccard threshold (0.7) is too "blunt" for idioms like path normalization.

### Recommended Algorithm: Winnowing (Fingerprinting)

This is the algorithm behind MOSS (Measure of Software Similarity). It uses a sliding window of tokens to create "k-grams."

* **How it works:** Tokenize the code, hash the k-grams, and select a subset (fingerprints). If two files share fingerprints, they share logic, even if the surrounding code is different.
* **Library:** **`pygments`** for robust Python tokenization + a custom implementation of the **Rabin-Karp** rolling hash.

---

## 3. Schema & Registry Analysis (Gaps 2, 4, 8)

These gaps involve "Shape" detection rather than logic detection.

### Recommended Approach: Type-Aware AST Walking

For **Gap 2 (Dataclasses)**, your detector should look for classes where the body consists exclusively of `AnnAssign` (Annotated Assignment) nodes.

* **Logic:** Filter for `ClassDef` nodes decorated with `dataclass`. Count the ratio of `AnnAssign` nodes to `FunctionDef` nodes. If `FunctionDef == 0`, it’s a pure data container.

### Recommended Approach: Constant Evaluation

For **Gap 4 (Registries)** and **Gap 8 (Exports)**, you need to analyze `Assign` nodes where the target is `__all__` or uppercase constants.

* **Library:** **`BabelFish`** or **`Beniget`**. These libraries help with "def-use chains," allowing you to see not just that a list exists, but that it is being populated by references to functions defined elsewhere in the module.

---

## 4. Natural Language Patterns (Gap 9)

Docstrings are prose, not code. ASTs treat them as simple strings.

### Recommended Algorithm: Fuzzy String Matching / Embeddings

* **Lightweight:** Use **`RapidFuzz`**. Calculate the Levenshtein distance between docstrings. Patterns like "Walks target directory recursively" will have very high similarity scores even with slight variations.
* **Heavyweight:** Use **`Sentence-Transformers`** (SBERT). Convert docstrings into vectors and calculate **Cosine Similarity**.
* $$\text{similarity} = \cos(\theta) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \|\mathbf{B}\|}$$


* This will catch "Finds Python files" vs. "Searches for .py files," which string matching might miss.



---

## Summary of Recommendations

| Gap | Recommended Strategy | Recommended Library |
| --- | --- | --- |
| **1, 3, 5 (Structure)** | AST Canonicalization + Structural Hashing | `LibCST` |
| **6 (Idioms)** | Token-based K-grams / Winnowing | `pygments` + `datasketch` |
| **2, 4, 8 (Shapes)** | Static Analysis / Def-Use Chains | `beniget` / `jedi` |
| **9 (Docstrings)** | Fuzzy Matching or Sentence Embeddings | `RapidFuzz` / `sentence-transformers` |

### Next Step

Would you like me to provide a **Python implementation of an AST "Blinder"** using `LibCST` to help you catch those identical-body functions (Gap 3)?