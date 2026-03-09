---
name: implement-feature
description: Implements features or bug fixes following TDD, mandatory planning, and documentation updates. Use when implementing a feature from _features/ after planning is complete.
disable-model-invocation: true
---

# Implement Feature or Bug Fix

Implement a feature or bug fix in one or more services/libraries following a structured workflow with mandatory planning, TDD, and documentation updates.

## Prerequisites

- Feature file must exist in `_features/` directory following the template format
- Feature file should contain: Background, This Task, and Testing Needed sections

## Instructions

You MUST follow these phases in order. **Planning is mandatory** - do not skip to implementation.

## Completion Checklist

**Check off each item as you complete it. Review this checklist throughout execution to ensure all tasks are completed.**

**Phase 1: Context Gathering**
- [ ] Step 1.1: Read relevant codebase context files from `docs/AI_CONTEXT/` directory
- [ ] Step 1.1: Read root `CHANGELOG.md` (or created if it doesn't exist)
- [ ] Step 1.2: Read feature file and extracted Background, This Task, and Testing Needed sections
- [ ] Step 1.3: Analyze scope

**Phase 2: Planning**
- [ ] Step 2.1: Created implementation plan using `create_plan` tool (saved to `.cursor/plans/{branch_name}/`)
- [ ] Step 2.2: Presented plan to user and received explicit approval before proceeding

**Phase 3: Implementation**
- [ ] Step 3.1: Wrote tests first (TDD approach) following service-specific patterns
- [ ] Step 3.1: Verified tests FAIL before implementation
- [ ] Step 3.2: Implemented code changes following the approved plan
- [ ] Step 3.3: Ran code quality tools (ruff/mypy for Python, lint/check for UI) and fixed issues
- [ ] Step 3.4: Ran tests again and verified they PASS
- [ ] Step 3.5: Completed service-specific validation (if applicable)

**Phase 4: Completion**
- [ ] Step 4.1: Updated root `CHANGELOG.md` under `## [Unreleased]` with plan and feature links
- [ ] Step 4.2: Updated relevant documentation in `docs/AI_CONTEXT/` directory
- [ ] Step 4.2: Updated service READMEs (if applicable)
- [ ] Step 4.3: Archived feature file to `_features/archive/{branch_name}/`
- [ ] Step 4.4: Ran full test suite for affected service(s) and all tests passed
- [ ] Step 4.4: Verified no code quality errors remain
- [ ] Step 4.4: Confirmed all files are ready for commit

---

## Phase 1: Context Gathering

### Step 1.1: Read Codebase Context

1. Read relevant context files from `docs/AI_CONTEXT/` directory based on feature scope:
   - **Always read**: `AI_CONTEXT_QUICK_REFERENCE.md` for URLs, commands, and configurations
   - **Always read**: `AI_CONTEXT_REPOSITORY.md` for system architecture and component relationships
   - **If affecting data loading services**: Read `AI_CONTEXT_DATA_LOADING.md`
   - **If affecting search engine services**: Read `AI_CONTEXT_SEARCH_ENGINE.md`
   - **If affecting API services**: Read `AI_CONTEXT_API_SERVICES.md`
   - **If affecting UI**: Read `AI_CONTEXT_UI.md`
   - **Always read**: `AI_CONTEXT_PATTERNS.md` for code patterns and conventions

2. Read root `CHANGELOG.md` (create if it doesn't exist) to understand recent changes and patterns.

### Step 1.2: Read Feature File

1. The user will provide the path to a feature file in `_features/` (e.g., `_features/my-feature.md`)
2. Read the feature file and extract: **Background**, **This Task**, and **Testing Needed**

### Step 1.3: Analyze Scope

Determine which service(s) or component(s) will be affected. Identify affected service(s) based on feature file description and task list.

---

## Phase 2: Planning (MANDATORY)

**You MUST create a plan before any implementation. Do not skip this phase.**

### Step 2.1: Create Implementation Plan

Use the `CreatePlan` tool to generate a detailed implementation plan. Save to `.cursor/plans/{branch_name}/`

### Step 2.2: Wait for User Approval

1. Present the plan summary to the user
2. **STOP and wait for user approval** before proceeding to implementation
3. Only proceed when user explicitly confirms

---

## Phase 3: Implementation (After Approval Only)

Follow the TDD workflow defined in project rules:

### Step 3.1: Write Tests First

Create or update tests based on the affected service type. Run tests and **verify they FAIL** before implementation.

**For Python services:** `pytest tests/test_*.py -v`
**For UI:** `npm run test:unit`

### Step 3.2: Implement Code Changes

Implement following the plan and service-specific patterns. Reference `docs/AI_CONTEXT/AI_CONTEXT_PATTERNS.md` for code organization.

### Step 3.3: Run Code Quality Tools

**Python:** `ruff check --fix src/` and `mypy src/`
**UI:** `npm run lint` and `npm run check`

### Step 3.4: Run Tests

Run tests again and **verify they PASS**.

### Step 3.5: Service-Specific Validation

Complete any service-specific validation (e.g., search schema, data loading).

---

## Phase 4: Completion

### Step 4.1: Update Changelog

Add entries under `## [Unreleased]` with plan and feature file links.

### Step 4.2: Update Documentation

Update relevant files in `docs/AI_CONTEXT/` and service READMEs.

### Step 4.3: Archive Feature File

Move to `_features/archive/{branch_name}/`

### Step 4.4: Final Validation

Run full test suite, verify no code quality errors, confirm ready for commit.

---

## Important Notes

- **Planning is mandatory**: Never skip Phase 2
- **TDD is required**: Always write failing tests before implementation
- **Archive, don't delete**: Feature files go to `_features/archive/{branch_name}/`
- See `_features/_template.md` for feature file template

## Scratchpad

If the orchestrator passes scratchpad path `_features/{feature_name}/scratchpad.md` and content, read it for context from the Feature Tasks phase (task count, critical path). The scratchpad is deleted when the feature folder is removed after implementation.

## Subagent Usage

**Must** use mcp_task with subagent_type "shell" for test execution and linting. This isolates verbose terminal output from the main conversation. Do not skip subagent invocation.
