# Tasks: Intelligent & Styled Console UX

**Input**: Design documents from `specs/004-console-styling-ux/`

## Phase 1: Foundational - Styling Infrastructure

**Purpose**: Create the centralized modules for handling all console output and styling, separating presentation from logic.

- [x] T001 [P] Create `src/cli/theme.py` to define all ANSI color codes and UI symbols (e.g., for status, priority) as constants.
- [x] T002 [P] Create `src/cli/renderer.py` to house all presentation-related logic.
- [x] T003 In `src/cli/renderer.py`, implement a `render_header` function that prints a styled title and a separator line.
- [x] T004 In `src/cli/renderer.py`, implement `render_success` and `render_error` functions that print messages with the appropriate color and symbol.
- [x] T005 In `src/cli/renderer.py`, implement a `render_task_list` function that takes a list of tasks and prints them in a formatted, aligned table. This initial version can just handle existing task attributes.

**Checkpoint**: A centralized rendering system is in place.

---

## Phase 2: Foundational - Model Extension

**Purpose**: Extend the core `Task` model to support the new intelligent features.

- [x] T006 In `src/models/task.py`, update the `Task` class `__init__` method to accept `due_date` and `recurrence_rule`.
- [x] T007 In `src/models/task.py`, update the `update` method to handle changes to `due_date` and `recurrence_rule`.

**Checkpoint**: The `Task` model now supports due dates and recurrence.

---

## Phase 3: User Story 1 & 2 - Implement Intelligent Features

**Goal**: Integrate the logic for setting and processing due dates and recurring tasks.

### Implementation

- [x] T008 [US1] In `src/cli/todo_app.py`, update `handle_add_command` and `handle_update_command` to parse and pass `due_date` arguments to the service layer.
- [x] T009 [US2] In `src/cli/todo_app.py`, update `handle_add_command` and `handle_update_command` to parse and pass `recurrence_rule` arguments.
- [x] T010 [US1, US2] In `src/services/task_service.py`, update `add_task` and `update_task` to handle the new `due_date` and `recurrence_rule` attributes.
- [x] T011 [US2] In `src/services/task_service.py`, modify the `complete_task` method to check for a `recurrence_rule` and, if present, create a new task with an advanced due date.

**Checkpoint**: The application's core logic now supports due dates and recurrence.

---

## Phase 4: User Story 3 - Integrate Styling into the UI

**Goal**: Refactor the CLI to use the new rendering system for all output, achieving a polished and consistent UX.

### Implementation

- [x] T012 [P] [US3] In `src/cli/todo_app.py`, import the new renderer and replace all `print` statements in `show_help` with calls to the renderer's functions (e.g., `render_header`).
- [x] T013 [P] [US3] In `src/cli/todo_app.py`, refactor `handle_add_command`, `handle_update_command`, and `handle_delete_command` to use `render_success` and `render_error` for all user feedback.
- [x] T014 [US3] In `src/cli/todo_app.py`, refactor `handle_list_command` to call the `render_task_list` function instead of printing tasks directly.
- [x] T015 [US3] In `src/cli/renderer.py`, enhance `render_task_list` to include columns for `Due Date` and `Recurrence`, and to apply the correct styling for overdue tasks, priorities, and status.

**Checkpoint**: All application output is now consistently styled and rendered through the new system.

---

## Phase 5: Polish & Validation

- [x] T016 Perform a final review of all console output for clarity, consistency, and correctness against the `styling-contract.md`.
- [x] T017 Validate that all Phase I, II, and III functionality works together as expected by running through scenarios in `quickstart.md`.

---

## Dependencies & Execution Order

1.  **Phase 1 (Styling Infrastructure)** and **Phase 2 (Model Extension)** can be done in parallel.
2.  **Phase 3 (Intelligent Features)** depends on Phase 2.
3.  **Phase 4 (Integration)** depends on Phase 1 and Phase 3.
4.  **Phase 5 (Polish)** must be done last.
