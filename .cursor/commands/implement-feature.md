# Implement Feature or Bug Fix

**Orchestrated workflow:** Use `/feature-pipeline {feature_name}` for the full pipeline, or `@implement-feature` skill for this phase only.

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
- [ ] Step 1.3: 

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
- [ ] Step 4.3b: Deleted original feature request files and folder (`_features/{feature_name}.md`, `_features/{feature_name}/`)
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

2. Read root `CHANGELOG.md` (create if it doesn't exist) to understand:
   - Recent changes and their patterns
   - Current state of the `[Unreleased]` section
   - Changelog entry format (version-less, date-based releases)

### Step 1.2: Read Feature File

1. The user will provide the path to a feature file in `_features/` (e.g., `_features/my-feature.md`)
2. Read the feature file and extract:
   - **Background**: Context for what and why the change is needed
   - **This Task**: Specific list of changes to implement
   - **Testing Needed**: Tests that must be created or updated

### Step 1.3: Analyze Scope

Determine which service(s) or component(s) will be affected:

**Service Categories:**

- **Data Loading Services** (`data_loading/`):
  - `glossary/` - YAML glossary processing and Firestore updates
  - `description/` - Documentation processing
  - `trust_score/` - Trust score metrics processing
  - `admin-db-clean/` - Database maintenance and cleanup

- **Search Engine Services** (`search_engine/`):
  - `firestore_reload/` - Full data synchronization to Discovery Engine
  - `firestore_incremental/` - Real-time synchronization of changes
  - `manage_schema/` - Search schema management

- **API Services** (`services/`):
  - `entity/` - Entity detail retrieval API
  - `admin-dq/` - Data quality monitoring API

- **User Interface** (`ui/dog/`):
  - Frontend application (SvelteKit)
  - Routes, components, stores, server API, search integration

- **Utilities** (`utils/`):
  - Development utilities and helper functions

**Identify affected service(s) based on:**
- Feature file description and task list
- Which component's functionality is being modified
- Cross-service dependencies (e.g., UI changes may require API changes)

---

## Phase 2: Planning (MANDATORY)

**You MUST create a plan before any implementation. Do not skip this phase.**

### Step 2.1: Create Implementation Plan

Use the `CreatePlan` tool to generate a detailed implementation plan that includes:

1. **Overview**: What the feature/fix accomplishes
2. **Files to Create/Modify**: List all files with specific changes
3. **Test Strategy**: Which tests to write first (TDD approach)
4. **Implementation Order**: Step-by-step implementation sequence
5. **Validation Steps**: How to verify the implementation works
6. **Documentation Updates**: What docs need updating

You will need to save the plan to `.cursor/plans/{branch_name}/` via the cat command.

Example: `cat > .cursor/plans/f-dna-8234-ui-next/002-install-and-configure-shadcn-ui.plan.md << 'PLAN_EOF'`

### Step 2.2: Wait for User Approval

After the plan is created:

1. Present the plan summary to the user
2. **STOP and wait for user approval** before proceeding to implementation
3. The user may request changes to the plan
4. Only proceed when user explicitly confirms

---

## Phase 3: Implementation (After Approval Only)

Follow the TDD workflow defined in project rules:

### Step 3.1: Write Tests First

1. Create or update tests based on the affected service type:

   **For Python Services** (data_loading, search_engine, services):
   - Create or update test files in the service's `tests/` directory
   - Follow black box testing principles
   - Use service-specific test fixtures and patterns
   - Reference `docs/AI_CONTEXT/AI_CONTEXT_PATTERNS.md` for testing patterns
   - Test files typically named `test_*.py`

   **For UI** (`ui/dog/`):
   - Create or update test files with `.test.ts` or `.test.js` extension
   - Place tests in the same directory as the code being tested
   - Use Vitest for unit/integration tests
   - Use Playwright for end-to-end tests
   - Reference `ui/dog/TESTING.md` for UI testing patterns

2. Run the tests and **verify they FAIL**:
   **For Python services:**
   ```bash
   cd <service_directory>
   source .venv/bin/activate
   pytest tests/test_*.py -v
   ```

   **For UI:**
   ```bash
   cd ui/dog
   npm run test:unit
   ```

   - If tests pass before implementation, the tests don't validate the changes
   - Adjust tests until they correctly validate the expected behavior and fail

### Step 3.2: Implement Code Changes

1. Implement the code changes following the plan
2. Follow service-specific patterns:
   - **Python services**: Reference `docs/AI_CONTEXT/AI_CONTEXT_PATTERNS.md` for code organization, logging, type hints, and error handling
   - **UI**: Reference `docs/AI_CONTEXT/AI_CONTEXT_UI.md` for component patterns, state management, and API integration
   - Follow existing code patterns in the affected service(s)
3. Use proper patterns:
   - **Python services**: Follow standard library → third-party → internal import organization
   - **Python services**: Use Cloud Logging setup pattern (see AI_CONTEXT_PATTERNS.md)
   - **UI**: Follow SvelteKit conventions and component structure
   - Maintain consistency with existing code in the service

### Step 3.3: Run Code Quality Tools

After code changes, fix style and type issues:

**For Python services:**
```bash
cd <service_directory>
source .venv/bin/activate
ruff check --fix src/
mypy src/  # If mypy is configured
```

**For UI:**
```bash
cd ui/dog
npm run lint
npm run check  # TypeScript type checking
```

### Step 3.4: Run Tests

1. Run the tests again and **verify they PASS**:

   **For Python services:**
   ```bash
   cd <service_directory>
   source .venv/bin/activate
   pytest tests/ -v
   ```

   **For UI:**
   ```bash
   cd ui/dog
   npm run test
   ```

2. If tests fail:
   - Validate implementation logic against the plan
   - Validate test logic against expected behavior
   - Fix issues and re-run until passing

### Step 3.5: Service-Specific Validation (If Needed)

**For search engine schema changes:**
- If search schema was modified, validate using the manage_schema service
- Reference `docs/AI_CONTEXT/AI_CONTEXT_SEARCH_ENGINE.md` for schema management

**For data loading services:**
- Validate data processing logic matches expected output format
- Reference service-specific README for validation steps

---

## Phase 4: Completion

### Step 4.1: Update Changelog

Create or update root `CHANGELOG.md` under the `## [Unreleased]` section:

1. **If `CHANGELOG.md` doesn't exist**, create it with this structure:
   ```markdown
   # Changelog

   All notable changes to this project will be documented in this file.

   ## [Unreleased]

   ```

2. Add entries under appropriate subsection (`### Added`, `### Changed`, `### Fixed`, or `### Removed`)
3. Include description of changes
4. Add links to the plan and archived feature file:

```markdown
### Added/Changed/Fixed
- Description of the change
  - Plan: [plan-name](.cursor/plans/{branch_name}/plan-name.plan.md)
  - Feature: [feature-name](_features/archive/{branch_name}/feature-name.md)
```

**Note:** The changelog uses a version-less format organized by release date. When a release is made, entries from `[Unreleased]` are moved to a new section with format `## YYYY-MM-DD` (e.g., `## 2024-01-15`).

### Step 4.2: Update Documentation

Review and update documentation based on what changed:

1. **Review relevant files in `docs/AI_CONTEXT/` directory**:
   - **If architectural changes**: Update `AI_CONTEXT_REPOSITORY.md`
   - **If data loading changes**: Update `AI_CONTEXT_DATA_LOADING.md`
   - **If search engine changes**: Update `AI_CONTEXT_SEARCH_ENGINE.md`
   - **If API service changes**: Update `AI_CONTEXT_API_SERVICES.md`
   - **If UI changes**: Update `AI_CONTEXT_UI.md`
   - **If new patterns/conventions**: Update `AI_CONTEXT_PATTERNS.md`
   - **If new URLs/commands**: Update `AI_CONTEXT_QUICK_REFERENCE.md`
   - Keep these files current for future AI agent context

2. **Update service READMEs** if applicable:
   - Add documentation for new public interfaces
   - Update examples if patterns changed
   - Service READMEs are typically in `<service_directory>/README.md`

### Step 4.3: Archive Feature File and Clean Up Originals

1. Move the completed feature file to the archive organized by branch name:
```bash
# Get the current branch name
BRANCH_NAME=$(git branch --show-current)

# Create branch-based archive directory if it doesn't exist
mkdir -p _features/archive/${BRANCH_NAME}

# Move the feature file to branch subdirectory
mv _features/<feature-file>.md _features/archive/${BRANCH_NAME}/<feature-file>.md
```

2. Delete the original feature request folder. Those files support the agent during development; the archived summary informs the user of why the change was made, the approach taken, and the tests covered.
```bash
# Remove the feature folder (planning/, plans/, tasks/)
rm -rf _features/<feature-name>/
```

**Note:** If the feature file lived at `_features/<feature-name>.md` (root), it was already moved in step 1. The folder `_features/<feature-name>/` contains planning docs, task lists, and task files—delete it after archiving.

### Step 4.4: Final Validation

1. Run the full test suite for affected service(s):

   **For Python services:**
   ```bash
   cd <service_directory>
   source .venv/bin/activate
   pytest tests/ -v
   ```

   **For UI:**
   ```bash
   cd ui/dog
   npm run test
   ```

2. Verify no code quality errors:

   **For Python services:**
   ```bash
   cd <service_directory>
   source .venv/bin/activate
   ruff check src/
   mypy src/  # If mypy is configured
   ```

   **For UI:**
   ```bash
   cd ui/dog
   npm run lint
   npm run check
   ```

3. Confirm all files are ready for commit

4. Review the **Completion Checklist** at the start of this document to ensure all items are checked before considering the job complete.

---

## Examples

### Example 1: Adding a New Feature to Glossary Service

**Feature File (`_features/add-glossary-validation.md`):**
```markdown
# Background
Need to add validation for glossary entries to ensure data quality before processing.

# This Task
- Add validation logic in `data_loading/glossary/src/`
- Update entry processing to validate before Firestore updates
- Add error handling for invalid entries

# Testing Needed
- Unit tests for validation logic
- Integration tests with invalid YAML files
- Error handling tests
```

**Plan Would Include:**
1. Create `data_loading/glossary/src/validation.py` with validation functions
2. Update `data_loading/glossary/src/glossary.py` to use validation
3. Add error logging for invalid entries
4. Tests in `data_loading/glossary/tests/test_validation.py`

**Changelog Entry:**
```markdown
### Added
- Validation for glossary entries before Firestore processing
  - Plan: [add-glossary-validation](.cursor/plans/{branch_name}/add-glossary-validation.plan.md)
  - Feature: [add-glossary-validation](_features/archive/{branch_name}/add-glossary-validation.md)
```

### Example 2: Fixing a Bug in Entity Service

**Feature File (`_features/fix-entity-caching.md`):**
```markdown
# Background
Entity service is not properly caching responses, causing performance issues.

# This Task
- Add response caching in `services/entity/src/`
- Implement cache invalidation logic
- Update error handling

# Testing Needed
- Test caching behavior
- Test cache invalidation
- Test error scenarios
```

**Changelog Entry:**
```markdown
### Fixed
- Entity service now properly caches responses for improved performance
  - Plan: [fix-entity-caching](.cursor/plans/{branch_name}/fix-entity-caching.plan.md)
  - Feature: [fix-entity-caching](_features/archive/{branch_name}/fix-entity-caching.md)
```

### Example 3: Adding UI Component

**Feature File (`_features/add-search-filters.md`):**
```markdown
# Background
Users need to filter search results by asset type and trust score.

# This Task
- Create filter component in `ui/dog/src/lib/components/`
- Add filter state management
- Integrate with search API

# Testing Needed
- Component unit tests
- Integration tests with search
- E2E tests for filter functionality
```

**Changelog Entry:**
```markdown
### Added
- Search filters for asset type and trust score in UI
  - Plan: [add-search-filters](.cursor/plans/{branch_name}/add-search-filters.plan.md)
  - Feature: [add-search-filters](_features/archive/{branch_name}/add-search-filters.md)
```

---

## Important Notes

- **Planning is mandatory**: Never skip Phase 2, even for "simple" changes
- **TDD is required**: Always write failing tests before implementation
- **Service boundaries matter**: Identify which service(s) are affected and follow service-specific patterns
- **Keep AI_CONTEXT files current**: Update relevant files in `docs/AI_CONTEXT/` directory for future changes
- **Archive then clean up**: Feature files go to `_features/archive/{branch_name}/`; then delete the original feature folder. Originals support the agent during development; the archive is the user-facing record.
- **Links in changelog**: Always include plan and feature file links
- **One feature per file**: Each feature file should describe a single coherent change
- **Version-less changelog**: Root `CHANGELOG.md` uses date-based releases, not version numbers
- **Service-specific testing**: Follow testing patterns appropriate for the service type (Python vs UI)

## Feature File Template Reference

Feature files in `_features/` should follow this template:

```markdown
# Background
User to add details of what and why the change is being done

# This Task
- a list of changes that need to be made

# Testing Needed
- a list of tests that should at least be made and or updated
```

See `_features/_template.md` for the template file.