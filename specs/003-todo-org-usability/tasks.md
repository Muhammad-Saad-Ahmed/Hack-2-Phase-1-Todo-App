# Tasks: Todo Organization & Usability Enhancements

**Input**: Design documents from `specs/003-todo-org-usability/`

## Phase 1: Setup
*(No setup tasks required as the project structure is already in place.)*

---

## Phase 2: Foundational - Model Extension

**Purpose**: Extend the core `Task` model to support new attributes for organization.

- [x] T001 [P] In `src/models/task.py`, define a `Priority` enum with `HIGH`, `MEDIUM`, and `LOW` values.
- [x] T002 In `src/models/task.py`, update the `Task` class `__init__` method to accept `priority` (with a default of `Priority.MEDIUM`) and `tags` (with a default of an empty list).
- [x] T003 In `src/models/task.py`, update the `update` method to handle changes to `priority` and `tags`.
- [x] T004 In `src/models/task.py`, update the `__str__` and `__repr__` methods to display the new `priority` and `tags` attributes for better readability.

**Checkpoint**: The `Task` model now supports priority and tags.

---

## Phase 3: User Story 1 & 2 - Prioritization and Tagging

**Goal**: Allow users to assign priorities and tags to tasks via the `add` and `update` commands.
**Independent Test**: Use `add` and `update` commands with `--priority` and `--tags` flags. Verify the results with the `list` command to ensure attributes are set and displayed correctly.

### Implementation for Prioritization and Tagging

- [x] T005 [US1] In `src/services/task_service.py`, modify the `add_task` method to accept and store the `priority`.
- [x] T006 [US2] In `src/services/task_service.py`, modify the `add_task` method to accept and store `tags`.
- [x] T007 [US1] In `src/services/task_service.py`, modify the `update_task` method to handle `priority` updates.
- [x] T008 [US2] In `src/services/task_service.py`, modify the `update_task` method to handle `tags` updates.
- [x] T009 [US1] [P] In `src/cli/todo_app.py`, update `handle_add_command` to parse the `--priority` argument.
- [x] T010 [US2] [P] In `src/cli/todo_app.py`, update `handle_add_command` to parse the `--tags` argument.
- [x] T011 [US1] [P] In `src/cli/todo_app.py`, update `handle_update_command` to parse the `--priority` argument.
- [x] T012 [US2] [P] In `src/cli/todo_app.py`, update `handle_update_command` to parse the `--tags` argument.
- [x] T013 In `src/cli/todo_app.py`, update the `show_help` method to include the new `--priority` and `--tags` flags for the `add` and `update` commands.

**Checkpoint**: Tasks can be created and updated with priorities and tags.

---

## Phase 4: User Story 3, 4 & 5 - Search, Filter & Sort

**Goal**: Enhance the `list` command to support searching, filtering, and sorting.
**Independent Test**: Use the `list` command with various combinations of `--search`, `--status`, `--priority`, `--tags`, and `--sort-by` flags to verify the output is correctly filtered and sorted.

### Implementation for Search, Filter & Sort

- [x] T014 [US3,US4,US5] In `src/services/task_service.py`, create a new `get_filtered_tasks` method. This method will accept parameters for searching (keyword), filtering (status, priority, tags), and sorting (sort key), and return a filtered and sorted list of tasks.
- [x] T015 [US3,US4,US5] In `src/cli/todo_app.py`, refactor `handle_list_command` to parse all the new filtering and sorting flags from the command string.
- [x] T016 In `src/cli/todo_app.py`, `handle_list_command` should call the new `get_filtered_tasks` service method with the parsed arguments and display the results.
- [x] T017 In `src/cli/todo_app.py`, update the `show_help` method to document the new `--search`, `--status`, `--priority`, `--tags`, and `--sort-by` flags for the `list` command.

**Checkpoint**: The `list` command is now a powerful tool for task discovery.

---

## Phase 5: Polish & Cross-Cutting Concerns

- [x] T018 Perform a final review of all console output for clarity, consistency, and correctness.
- [x] T019 Validate that all Phase I and Phase II functionality works together as expected by running through scenarios in `quickstart.md`.

---

## Dependencies & Execution Order

- **Phase 2** must be completed before **Phase 3**.
- **Phase 3** and **Phase 4** can be worked on in parallel after Phase 2 is complete.
- **Phase 5** should be done last.

### Parallel Opportunities
- Within Phase 3, the CLI changes (T009-T012) can be worked on in parallel with the service layer changes (T005-T008) after the model is updated.
- The user stories themselves are largely independent and could be broken up further for parallel development if needed.
