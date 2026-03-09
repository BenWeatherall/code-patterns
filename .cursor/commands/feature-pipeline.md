# Feature Pipeline

Orchestrates the full feature development workflow: Research → Plan → Task List → Feature Tasks → Implement. Use subagents and skills for each phase to isolate context and leverage specialized workflows.

## Invocation

`/feature-pipeline {feature_name}` or `/feature-pipeline {feature_name} {phase}`

- **feature_name**: Required. The feature identifier (e.g., `add-caching`, `fix-auth-bug`). Used for `_features/{feature_name}/` paths.
- **phase**: Optional. Run only a specific phase: `research`, `plan`, `task-list`, `feature-tasks`, or `implement`. If omitted, run from the first incomplete phase.

## Prerequisites Between Phases

| Phase | Prerequisites |
|-------|---------------|
| Research | Feature file `_features/{feature_name}.md` exists with Background, This Task, Testing Needed |
| Plan | `_features/{feature_name}/planning/` contains impacted-systems, new-systems, possible-solutions, selected-solution |
| Task List | `_features/{feature_name}/plans/master/` contains overview, architecture, interfaces, implementation, testing, dependencies, documentation |
| Feature Tasks | Implementation plan and task list exist |
| Implement | Plan approved by user; task documents in `_features/{feature_name}/tasks/` |

If prerequisites are missing, complete the prior phase first or request the user to provide them.

## Phase Execution

### Phase 1: Research

1. Apply the `@research-feature` skill (or invoke `/research-feature`).
2. **Must** use mcp_task with subagent_type "explore" and thoroughness "medium" to search the codebase for impacted systems, existing patterns, and relevant modules.
3. Synthesize findings into planning documents in `_features/{feature_name}/planning/`:
   - impacted-systems.md
   - new-systems.md
   - possible-solutions.md
   - selected-solution.md
4. Ensure all files obey `@.cursor/rules/content_length.mdc`.

### Phase 2: Plan

1. Verify research phase is complete (all planning docs exist).
2. Apply the `@plan-feature` skill (or invoke `/plan-feature`).
3. **Must** use mcp_task with subagent_type "generalPurpose" for context-heavy plan synthesis.
4. Create implementation plan in `_features/{feature_name}/plans/master/`:
   - overview.md, architecture.md, interfaces.md, implementation.md, testing.md, dependencies.md, documentation.md

### Phase 3: Task List

1. Verify plan phase is complete.
2. Apply the `@task-list` skill (or invoke `/task-list`).
3. **Must** use mcp_task with subagent_type "generalPurpose" to generate the task list from implementation plans.
4. Generate high-level task list markdown named `{feature_name}-task-list.md`.

### Phase 4: Feature Tasks

1. Verify plan and task list exist.
2. Apply the `@feature-tasks` skill (or invoke `/feature-tasks`).
3. **Must** use mcp_task with subagent_type "generalPurpose" for task decomposition.
4. Create individual task documents in `_features/{feature_name}/tasks/` with format `{priority}-{task-name}.md`.

### Phase 5: Implement

1. Verify plan has been presented and approved by the user.
2. Apply the `@implement-feature` skill (or invoke `/implement-feature`).
3. **Must** use mcp_task with subagent_type "shell" for test execution and linting to isolate verbose output.
4. Follow TDD: write failing tests first, implement, verify tests pass, update changelog and docs, archive feature file.
5. Delete the original feature request files and folder (`_features/{feature_name}.md` and `_features/{feature_name}/`). Rationale: those files support the agent during development; the archived summary informs the user of why the change was made, the approach taken, and the tests covered.

## Subagent Strategy

Subagents **must** be used for every phase. Do not skip subagent invocation.

| Phase | Subagent Type | Purpose |
|-------|---------------|---------|
| Research | explore | Codebase search; isolates large exploration output |
| Plan | generalPurpose | Context-heavy plan synthesis |
| Task List | generalPurpose | Generate task list from implementation plans |
| Feature Tasks | generalPurpose | Task decomposition with many dependencies |
| Implement | shell | Running tests, ruff, mypy, npm commands |

## Rules and Standards

- All phases must adhere to `@.cursor/rules/development_practices.mdc` (TDD, models first, dependency injection, black box testing).
- All documentation must obey `@.cursor/rules/content_length.mdc` (500 lines max; split with index.md if needed).
- Reference `@docs/AI_CONTEXT/` when available. If missing, run `/update_context` first or proceed with available project structure.

## Output Summary

After each phase, summarize what was created and what the next phase requires. If the user requested a specific phase only, stop after that phase completes.
