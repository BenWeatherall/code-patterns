# Possible Solutions

## External Libraries vs Internal

| Approach | Pros | Cons |
|----------|------|------|
| **Internal (stdlib + networkx)** | Minimal deps, full control, matches user spec exactly | More code to maintain |
| **Chasten / ASTsearch / pyoak** | Rich AST querying | Overkill for method-name hashing; different abstraction |
| **ast-grep (Python API)** | Pattern matching | PyO3/Rust; heavier; not aligned with simple AST walk |

**Recommendation:** Internal solution. The four detectors are straightforward: AST walking, signature extraction, graph building, and set similarity. Stdlib `ast` plus `networkx` suffice. External AST libraries add complexity without clear benefit for this use case.

## Inheritance Graph Library

| Option | Pros | Cons |
|--------|------|------|
| **networkx** | Standard, out-degree trivial, well-documented | Extra dependency |
| Manual dict/list | No deps | Reinventing graph ops |

**Recommendation:** networkx – user spec explicitly references it; out-degree and hub detection are one-liners.

## Report Output

| Option | Pros | Cons |
|--------|------|------|
| **Markdown** | Human/AI readable, user requirement | N/A |
| JSON | Machine parseable | Not primary requirement |
| Both | Flexible | Extra complexity |

**Recommendation:** Markdown only. User requirement: "markdown report to aid an AI Agent."
