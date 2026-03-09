# Feature Pipeline

Orchestrates the full feature development workflow: Research → Plan → Task List → Feature Tasks → Implement. Use subagents and skills for each phase to isolate context and leverage specialized workflows. Uses a **scratchpad** to share state between agents and resume from the correct phase.

## Invocation

`/feature-pipeline {feature_name}` or `/feature-pipeline {feature_name} {phase}`

- **feature_name**: Required. The feature identifier (e.g., `add-caching`, `fix-auth-bug`). Used for `_features/{feature_name}/` paths.
- **phase**: Optional. Run only a specific phase: `research`, `plan`, `task-list`, `feature-tasks`, or `implement`. If omitted, read the scratchpad and file system to determine the first incomplete phase, then run from there.

## Scratchpad

The pipeline uses a shared markdown scratchpad at `_features/{feature_name}/scratchpad.md` so agents can verify progress and jump to the correct action(s). The scratchpad persists across invocations and subagent calls.

### Scratchpad Location

`_features/{feature_name}/scratchpad.md`

### Scratchpad Format

```markdown
# Feature Pipeline Scratchpad: {feature_name}

## State
- Last updated: {ISO timestamp}
- Current phase: {phase name}
- Completed phases: [research, plan, task-list, feature-tasks, implement]

## Phase Progress
### Research
- Status: done | in-progress | not-started
- Outputs: [impacted-systems.md, new-systems.md, possible-solutions.md, selected-solution.md]
- Notes: {key findings for next phases}

### Plan
- Status: done | in-progress | not-started
- Outputs: [overview.md, architecture.md, ...]
- Notes: {key decisions}

### Task List
- Status: done | in-progress | not-started
- Outputs: [{feature_name}-task-list.md]
- Notes: {priorities, dependencies}

### Feature Tasks
- Status: done | in-progress | not-started
- Outputs: [tasks/*.md]
- Notes: {task count, critical path}

### Implement
- Status: done | in-progress | not-started
- Notes: {blockers, approval status}

## Next Actions
- [ ] action 1
- [ ] action 2

## Notes
- Blockers, context, or handoff info for the next agent
```

### Scratchpad Usage

1. **Before running any phase**: Read `_features/{feature_name}/scratchpad.md` (if it exists). Parse `Completed phases` and `Phase Progress` to determine the first incomplete phase. If the user specified a phase, run that phase; otherwise run the first incomplete phase.
2. **Before invoking a subagent**: Pass the scratchpad path and current scratchpad content in the task description so the subagent has context from prior phases.
3. **After each phase completes**: Update the scratchpad: set the phase status to `done`, append outputs and notes, update `Completed phases`, set `Next Actions`, and update `Last updated`.
4. **If scratchpad does not exist**: Create it with all phases `not-started`, then proceed with Research (or the user-specified phase).

### Determining First Incomplete Phase (when phase omitted)

If no phase was specified, determine the first incomplete phase by:

1. **Read scratchpad** (if it exists): Use `Completed phases` and `Phase Progress` status.
2. **Verify with file system**: Even if scratchpad says a phase is done, optionally verify key outputs exist (e.g., Research → `planning/selected-solution.md` exists; Plan → `plans/master/overview.md` exists).
3. **Fallback order**: Research → Plan → Task List → Feature Tasks → Implement. The first phase whose prerequisites are not fully met is the one to run.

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

### Step 0: Check Scratchpad (Always First)

1. Read `_features/{feature_name}/scratchpad.md` if it exists.
2. If no phase was specified: determine the first incomplete phase from scratchpad or by checking the file system (see Prerequisites table).
3. If scratchpad exists: include its content in the subagent task description for context.
4. If scratchpad does not exist: create it with all phases `not-started`, then proceed.

### Phase 1: Research

1. Apply the `@research-feature` skill (or invoke `/research-feature`).
2. **Must** use mcp_task with subagent_type "explore" and thoroughness "medium" to search the codebase for impacted systems, existing patterns, and relevant modules. Pass scratchpad path and content in the task description.
3. Synthesize findings into planning documents in `_features/{feature_name}/planning/`:
   - impacted-systems.md
   - new-systems.md
   - possible-solutions.md
   - selected-solution.md
4. Ensure all files obey `@.cursor/rules/content_length.mdc`.
5. **Update scratchpad**: Set Research status to `done`, list outputs, add key findings to Notes, update Completed phases, set Next Actions.

### Phase 2: Plan

1. Verify research phase is complete (all planning docs exist). Read scratchpad for Research notes.
2. Apply the `@plan-feature` skill (or invoke `/plan-feature`).
3. **Must** use mcp_task with subagent_type "generalPurpose" for context-heavy plan synthesis. Pass scratchpad path and content in the task description.
4. Create implementation plan in `_features/{feature_name}/plans/master/`:
   - overview.md, architecture.md, interfaces.md, implementation.md, testing.md, dependencies.md, documentation.md
5. **Update scratchpad**: Set Plan status to `done`, list outputs, add key decisions to Notes, update Completed phases, set Next Actions.

### Phase 3: Task List

1. Verify plan phase is complete. Read scratchpad for Plan notes.
2. Apply the `@task-list` skill (or invoke `/task-list`).
3. **Must** use mcp_task with subagent_type "generalPurpose" to generate the task list from implementation plans. Pass scratchpad path and content in the task description.
4. Generate high-level task list markdown named `{feature_name}-task-list.md`.
5. **Update scratchpad**: Set Task List status to `done`, list outputs, add priorities/dependencies to Notes, update Completed phases, set Next Actions.

### Phase 4: Feature Tasks

1. Verify plan and task list exist. Read scratchpad for Task List notes.
2. Apply the `@feature-tasks` skill (or invoke `/feature-tasks`).
3. **Must** use mcp_task with subagent_type "generalPurpose" for task decomposition. Pass scratchpad path and content in the task description.
4. Create individual task documents in `_features/{feature_name}/tasks/` with format `{priority}-{task-name}.md`.
5. **Update scratchpad**: Set Feature Tasks status to `done`, list outputs, add task count/critical path to Notes, update Completed phases, set Next Actions.

### Phase 5: Implement

1. Verify plan has been presented and approved by the user. Read scratchpad for Feature Tasks notes.
2. Apply the `@implement-feature` skill (or invoke `/implement-feature`).
3. **Must** use mcp_task with subagent_type "shell" for test execution and linting to isolate verbose output. Pass scratchpad path and content in the task description.
4. Follow TDD: write failing tests first, implement, verify tests pass, update changelog and docs, archive feature file.
5. Delete the original feature request files and folder (`_features/{feature_name}.md` and `_features/{feature_name}/`). Rationale: those files support the agent during development; the archived summary informs the user of why the change was made, the approach taken, and the tests covered. **Delete the scratchpad** when deleting the feature folder (scratchpad is no longer needed after implementation).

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

After each phase, summarize what was created and what the next phase requires. **Always update the scratchpad** before finishing so the next invocation (or subagent) can resume correctly. If the user requested a specific phase only, stop after that phase completes.
