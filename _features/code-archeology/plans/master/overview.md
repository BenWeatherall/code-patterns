# Overview: Code Archeology Tools

## Purpose

Implement four pattern-detection tools (AST structure, signature clustering, inheritance graph, boilerplate/Jaccard) and an overarching reporter that combines their findings into a markdown report for AI agents.

## Objectives

- Four detectors: AST method shapes, function signatures, inheritance hubs, Jaccard similarity
- Reporter: run detectors, combine into single markdown
- CLI entry point for report generation
- Tests for each detector and reporter

## Success Criteria

- Each detector produces correct results on sample codebases
- Reporter emits valid markdown with all sections
- Full test suite passes; install script works

## Constraints

- Python 3.12+
- Stdlib `ast` plus `networkx` only (no external AST libraries)
- All modules ≤ 500 lines (content_length rule)
