# Detector Ingestion Test Files

Input files for detector unit tests. Each subfolder maps to a detector and scenario.

| Path | Detector | Scenario |
|------|----------|----------|
| `ast_structure/two_classes/` | AST structure | Two classes with identical method shapes (`run`, `undo`) → grouped |
| `ast_structure/empty/` | AST structure | Class with no methods → excluded |
| `ast_structure/single/` | AST structure | Single class with one method → not reported |
| `ast_structure/nested/` | AST structure | Files in subdirs → recursive traversal |
| `signature_clustering/two_files_same/` | Signature clustering | Same `handle(request, response)` in two files → grouped |
| `signature_clustering/single_file/` | Signature clustering | Unique signature in one file → excluded |
| `signature_clustering/different_signatures/` | Signature clustering | `f(a)` vs `f(a,b)` → not grouped |
| `signature_clustering/nested/` | Signature clustering | Same signature in subdir → recursive |
| `inheritance_graph/hub_base/` | Inheritance graph | Base with two children → highest out_degree |
| `inheritance_graph/no_inheritance/` | Inheritance graph | Standalone class → minimal output |
| `inheritance_graph/nested/` | Inheritance graph | Child in subdir → recursive |
| `boilerplate/similar/` | Boilerplate (Jaccard) | Nearly identical files → similarity ≥ 0.7 |
| `boilerplate/different/` | Boilerplate | Completely different content → excluded |
| `boilerplate/threshold/` | Boilerplate | Shared vs unique lines → threshold test |
| `boilerplate/nested/` | Boilerplate | Copy in subdir → recursive |
