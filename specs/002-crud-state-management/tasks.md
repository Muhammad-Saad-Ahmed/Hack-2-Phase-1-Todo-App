# Tasks: CRUD Completion & Task State Management

**Input**: Design documents from `specs/002-crud-state-management/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/

## Phase 1: Setup
*(No setup tasks required as the project structure is already in place.)*

---

## Phase 2: Foundational Tasks
*(No foundational tasks required.)*

---

## Phase 3: User Story 1 - Update a Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to update the title and/or description of an existing task.

**Independent Test**: Create a task, use the `update` command to change its title and/or description, then use the `list` command to verify the changes are reflected.

### Implementation for User Story 1

- [x] T001 [US1] In `src/services/task_service.py`, add the `update_task` method to the `TaskService` class. This method should find a task by its ID and update its `title` and/or `description` attributes based on the provided arguments.
- [x] T002 [US1] In `src/cli/todo_app.py`, implement the `update_task` function. This function will parse the 'update' command, the task ID, and the optional `--title` and `--description` arguments, then call the `update_task` method in the `TaskService`.
- [x] T003 [US1] In `main.py`, modify the command-line parsing logic to recognize the `update` command and delegate its arguments to the `todo_app.update_task` function.

**Checkpoint**: At this point, the `update` command should be fully functional.

---

## Phase 4: User Story 2 - Delete a Task (Priority: P1)

**Goal**: Allow users to permanently delete a task from the list.

**Independent Test**: Create a task, use the `delete` command with its ID, then use the `list` command to confirm the task has been removed.

### Implementation for User Story 2

- [x] T004 [US2] In `src/services/task_service.py`, add the `delete_task` method to the `TaskService` class. This method will find a task by its ID and remove it from the in-memory storage.
- [x] T005 [US2] In `src/cli/todo_app.py`, implement the `delete_task` function. This function will parse the 'delete' command and the task ID, then call the `delete_task` method in the `TaskService`.
- [x] T006 [US2] In `main.py`, add the necessary logic to handle the `delete` command and delegate to `todo_app.delete_task`.

**Checkpoint**: At this point, the `delete` command should be fully functional.

---

## Phase 5: User Story 3 - Toggle Task Completion (Priority: P1)

**Goal**: Allow users to mark a task as 'complete' or 'incomplete'.

**Independent Test**: Create a task, use the `complete` command and verify its status changes. Then use the `uncomplete` command and verify the status reverts.

### Implementation for User Story 3

- [x] T007 [US3] In `src/services/task_service.py`, add the `update_task_status` method to the `TaskService` class. This method will find a task by ID and set its `status` attribute.
- [x] T008 [US3] In `src/cli/todo_app.py`, implement two new functions: `complete_task` and `uncomplete_task`. These will parse their respective commands and call the `update_task_status` method in the `TaskService` with the correct status.
- [x] T009 [US3] In `main.py`, add logic to handle the `complete` and `uncomplete` commands, delegating to the new functions in `todo_app.py`.

**Checkpoint**: All user stories should now be independently functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [x] T010 Review and refine all new console output messages for clarity, consistency, and correctness, ensuring they match the CLI contract.

---

## Dependencies & Execution Order

- **User Stories**: All user stories (Update, Delete, Toggle) can be implemented in any order or in parallel as they modify different parts of the service and CLI layers without direct dependencies on each other.
- **Within Each User Story**: The service layer method should be implemented before the CLI function that calls it. The `main.py` update is the final step for each command.

## Implementation Strategy

### Incremental Delivery
1.  Implement User Story 1 (Update) → Test independently.
2.  Implement User Story 2 (Delete) → Test independently.
3.  Implement User Story 3 (Toggle) → Test independently.
4.  Complete the final Polish phase.
