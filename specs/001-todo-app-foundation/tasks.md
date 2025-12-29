# Tasks: Todo App Foundation & Task Creation

**Input**: Design documents from `/specs/001-todo-app-foundation/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Initialize Python 3.13 project with standard library dependencies only
- [x] T003 [P] Create src/models/, src/services/, src/cli/, src/lib/ directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create base Task model in src/models/task.py
- [x] T005 [P] Create in-memory storage structure in src/services/task_storage.py
- [x] T006 [P] Create task service in src/services/task_service.py
- [x] T007 Create basic CLI framework in src/cli/todo_app.py
- [x] T008 Create __init__.py files in src/lib/, src/models/, src/services/, src/cli/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and optional description via console input

**Independent Test**: User can enter a task title and description via console input, and the task appears in the task list with a unique ID.

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement Task class with id, title, description, completed flag in src/models/task.py
- [x] T010 [P] [US1] Implement in-memory storage with list and dictionary in src/services/task_storage.py
- [x] T011 [US1] Implement add_task method in src/services/task_service.py
- [x] T012 [US1] Implement add command in src/cli/todo_app.py
- [x] T013 [US1] Add unique ID generation using auto-incrementing integer in src/services/task_service.py
- [x] T014 [US1] Add validation to ensure title is provided in src/services/task_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Enable users to view all tasks with their unique IDs, titles, and descriptions

**Independent Test**: User can enter "view tasks" command and see a list of all tasks with their unique IDs, titles, and descriptions.

### Implementation for User Story 2

- [x] T015 [P] [US2] Implement get_all_tasks method in src/services/task_service.py
- [x] T016 [US2] Implement list command in src/cli/todo_app.py
- [x] T017 [US2] Implement formatted display of tasks in src/cli/todo_app.py
- [x] T018 [US2] Add logic to handle empty task list in src/cli/todo_app.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - View Empty Task List (Priority: P3)

**Goal**: Display a clear message when the task list is empty

**Independent Test**: When there are no tasks in memory, the app displays an appropriate message instead of showing an empty list.

### Implementation for User Story 3

- [x] T019 [US3] Enhance list command to show "No tasks in your list. Add a task to get started!" when empty in src/cli/todo_app.py
- [x] T020 [US3] Add proper message formatting for empty list scenario in src/cli/todo_app.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T021 [P] Add help command implementation in src/cli/todo_app.py
- [x] T022 [P] Add exit/quit command implementation in src/cli/todo_app.py
- [x] T023 [P] Add command loop structure in src/cli/todo_app.py
- [x] T024 [P] Add error handling for invalid commands in src/cli/todo_app.py
- [x] T025 [P] Add basic documentation comments to all modules
- [x] T026 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 components (Task model, storage)
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US2 components (list command)

### Within Each User Story

- Models before services
- Services before CLI implementation
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
T009 [P] [US1] Implement Task class with id, title, description, completed flag in src/models/task.py
T010 [P] [US1] Implement in-memory storage with list and dictionary in src/services/task_storage.py

# Launch all services for User Story 1 together:
T011 [US1] Implement add_task method in src/services/task_service.py
T013 [US1] Add unique ID generation using auto-incrementing integer in src/services/task_service.py
T014 [US1] Add validation to ensure title is provided in src/services/task_service.py

# Launch CLI implementation for User Story 1:
T012 [US1] Implement add command in src/cli/todo_app.py
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence