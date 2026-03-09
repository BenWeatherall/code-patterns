# Dataclass Return Types

## Background

The code-patterns detectors and reporter use dictionaries and lists of tuples for fixed return types. The project's development practices specify using models for transferring complex or nested data. Replacing these with dataclasses improves type safety, IDE support, and clarity.

## This Task

Replace dictionary and tuple-based return types with dataclasses across detectors and reporter:

1. **Define dataclasses** – Create dataclass models for each detector's return structure
2. **Update detectors** – Return dataclass instances instead of dicts/lists of tuples
3. **Update reporter** – Consume dataclass instances in formatters
4. **Nested dataclasses** – Use nested dataclasses where structure warrants it

## Testing Needed

- Existing tests must pass; update assertions to use dataclass attributes
- Black-box testing: validate returned objects, not internal structure
- No new dependencies required (stdlib `dataclasses`)
