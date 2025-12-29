# Feature Specification: Todo Organization & Usability Enhancements

**Feature Branch**: `003-todo-org-usability`  
**Created**: 2025-12-29  
**Status**: Draft  
**Input**: User description: "Phase II: Todo Organization & Usability Enhancements Objective: Enhance the Phase I Todo console application with organization, discovery, and usability features to make it practical for real-world usage. Scope: This phase builds directly on Phase I without breaking existing functionality. Features in scope: 1. Priorities: - Assign priority levels to tasks: high, medium, low - Priority must be optional for existing tasks - Default priority behavior must be defined 2. Tags / Categories: - Assign one or more labels to a task (e.g., work, home, study) - Tasks can exist without tags - Tags are used for filtering and organization 3. Search & Filter: - Search tasks by keyword (title or description) - Filter tasks by: - completion status - priority level - tag/category - due date (if available from previous phase) 4. Sorting: - Sort tasks by: - due date - priority - alphabetical order (title) - Sorting must not mutate underlying task data Success criteria: - User can organize tasks using priorities and tags - Search returns accurate results - Filters can be applied independently or together - Sorting produces predictable and stable output - All Phase I functionality continues to work correctly Technical constraints: - Python 3.13+ - Console-based interaction only - In-memory storage only - No external libraries beyond standard Python"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Prioritize Tasks (Priority: P1)

As a user, I want to assign priority levels (high, medium, low) to my tasks so I can focus on what's most important.

**Why this priority**: Task prioritization is fundamental for effective task management and directly impacts user efficiency.

**Independent Test**: Create tasks with different priorities, then list them to verify priorities are displayed and can be updated.

**Acceptance Scenarios**:

1. **Given** I am adding a new task, **When** I specify "High" priority, **Then** the task is created with "High" priority.
2. **Given** I am adding a new task without specifying priority, **When** the task is created, **Then** it is assigned "Medium" priority by default.
3. **Given** an existing task with ID '1', **When** I update its priority to "Low", **Then** task '1' reflects "Low" priority.
4. **Given** an existing task without priority, **When** I update its priority to "High", **Then** task '1' reflects "High" priority.
5. **Given** I try to assign an invalid priority (e.g., "Urgent"), **When** the operation is performed, **Then** the system displays an error and the task's priority remains unchanged.

---

### User Story 2 - Tag Tasks (Priority: P1)

As a user, I want to assign one or more tags (e.g., work, home, study) to my tasks so I can categorize and group them.

**Why this priority**: Tags provide flexible categorization, crucial for organizing diverse tasks.

**Independent Test**: Create tasks with and without tags, update tags on existing tasks, then list tasks to verify tags are displayed correctly.

**Acceptance Scenarios**:

1. **Given** I am adding a new task, **When** I specify tags "work, urgent", **Then** the task is created with both tags.
2. **Given** I am adding a new task without specifying tags, **When** the task is created, **Then** it has no tags.
3. **Given** an existing task with ID '1', **When** I update its tags to "personal, shopping", **Then** task '1' reflects "personal, shopping" tags.
4. **Given** an existing task with ID '1' has tags "work", **When** I update its tags to an empty list, **Then** task '1' has no tags.

---

### User Story 3 - Search Tasks (Priority: P1)

As a user, I want to search for tasks by keywords in their title or description so I can quickly find specific tasks.

**Why this priority**: Efficient task discovery is critical, especially as the number of tasks grows.

**Independent Test**: Create tasks with various titles and descriptions, then search for keywords that should match and keywords that should not, verifying results.

**Acceptance Scenarios**:

1. **Given** tasks exist with titles "Buy milk" and "Pay bills" and descriptions "Grocery list" and "Electricity bill", **When** I search for "milk", **Then** "Buy milk" task is returned.
2. **Given** tasks exist, **When** I search for "bill", **Then** "Pay bills" task is returned.
3. **Given** tasks exist, **When** I search for a keyword with no matches, **Then** no tasks are returned and a "No matching tasks" message is displayed.

---

### User Story 4 - Filter Tasks (Priority: P1)

As a user, I want to filter my tasks by completion status, priority level, or tags so I can view relevant subsets of my tasks.

**Why this priority**: Filtering allows users to narrow down their focus, improving task management efficiency.

**Independent Test**: Create a diverse set of tasks (completed, incomplete, various priorities, various tags), then apply filters individually and in combination, verifying the correct subset of tasks is returned.

**Acceptance Scenarios**:

1. **Given** a mix of complete and incomplete tasks, **When** I filter by "incomplete", **Then** only incomplete tasks are displayed.
2. **Given** a mix of high, medium, and low priority tasks, **When** I filter by "High" priority, **Then** only high priority tasks are displayed.
3. **Given** tasks with tags "work" and "home", **When** I filter by tag "work", **Then** only tasks tagged "work" are displayed.
4. **Given** tasks with various statuses, priorities, and tags, **When** I filter by "incomplete" AND "High" priority AND "work" tag, **Then** only tasks matching all criteria are displayed.
5. **Given** filters are applied that result in no matches, **When** tasks are displayed, **Then** a "No matching tasks" message is displayed.

---

### User Story 5 - Sort Tasks (Priority: P2)

As a user, I want to sort my tasks by priority or alphabetical order (title) so I can organize my task list in meaningful ways.

**Why this priority**: While useful, sorting is secondary to basic prioritization, tagging, and filtering for core usability.

**Independent Test**: Create tasks with varying priorities and titles, then apply sorting by priority and title, verifying the order of displayed tasks.

**Acceptance Scenarios**:

1. **Given** a list of tasks with different priorities (High, Medium, Low), **When** I sort by priority, **Then** tasks are displayed in High to Low order.
2. **Given** a list of tasks with different titles, **When** I sort by title, **Then** tasks are displayed in alphabetical order of their titles.
3. **Given** a list of tasks, **When** I apply a sort order, **Then** the order of tasks in the underlying storage remains unchanged.
4. **Given** I try to sort by an unknown criterion, **When** the operation is performed, **Then** the system displays an error and the list remains unsorted.

### Edge Cases

- What happens if a search keyword is not found? (No tasks returned, informative message).
- What happens if a filter criterion yields no tasks? (No tasks returned, informative message).
- How are multiple tags handled in filtering (AND vs. OR logic)? (AND logic: tasks must have ALL specified tags).
- What is the behavior if no due date is present when sorting by due date? (Tasks without due dates appear last).
- What happens if a task has an invalid priority string during loading (should be handled by a default or error)? (Default to 'Medium' or raise error during loading/validation).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to assign a priority (High, Medium, Low) to a task.
- **FR-002**: Priority MUST be optional for tasks; existing tasks without priority assigned should retain their state (no priority).
- **FR-003**: A default priority of 'Medium' MUST be assigned if no priority is explicitly provided during task creation or update.
- **FR-004**: System MUST allow users to assign one or more tags (strings) to a task.
- **FR-005**: Tasks MUST be able to exist without any tags.
- **FR-006**: System MUST implement a search function that matches keywords in task titles and descriptions (case-insensitive).
- **FR-007**: System MUST implement filtering capabilities by completion status (complete/incomplete).
- **FR-008**: System MUST implement filtering capabilities by priority level (High, Medium, Low).
- **FR-009**: System MUST implement filtering capabilities by tags (tasks must have ALL specified tags).
- **FR-010**: Filters MUST be combinable (e.g., show incomplete, high-priority tasks tagged 'work').
- **FR-011**: System MUST allow sorting tasks by priority (High > Medium > Low).
- **FR-012**: System MUST allow sorting tasks by alphabetical order of their title.
- **FR-013**: Sorting operations MUST NOT modify the underlying task data order.
- **FR-014**: All existing Phase I functionality (add, list, update, delete, complete) MUST continue to work as expected.
- **FR-015**: System MUST validate input for priority and tags, providing informative error messages for invalid values.
- **FR-016**: Tasks without a set priority appear after tasks with 'Low' priority when sorted by priority.

### Key Entities *(include if feature involves data)*

- **Task**: Represents a single to-do item.
    - **Attributes**: `id` (Integer), `title` (String), `description` (String), `status` (String, Enum: 'incomplete', 'complete'), `priority` (String, Enum: 'High', 'Medium', 'Low', Optional), `tags` (List of Strings, Optional).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully assign, modify, and retrieve tasks with 'High', 'Medium', or 'Low' priority.
- **SC-002**: 100% of newly created tasks without explicit priority are assigned 'Medium' priority.
- **SC-003**: Users can successfully assign multiple tags to a task and accurately retrieve tasks based on single or multiple specified tags.
- **SC-004**: Keyword searches (case-insensitive, title or description) consistently return all and only matching tasks.
- **SC-005**: Filters for completion status, priority, and tags can be applied individually and in combination, yielding 100% correct subsets of tasks.
- **SC-006**: Task lists can be sorted by priority and title (alphabetically), producing consistent and stable ordering without altering stored task data.
- **SC-007**: All existing CRUD operations (add, list, update, delete, complete) from Phase I continue to function correctly and seamlessly integrate with new `priority` and `tags` attributes.
- **SC-008**: The application handles invalid input for priority and tags gracefully, providing clear, user-friendly error messages.

## Technical Constraints

- **Language**: Python 3.13+
- **Interaction**: Console-based only
- **Storage**: In-memory storage only
- **Libraries**: No external libraries beyond standard Python