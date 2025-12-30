# Feature Specification: Intelligent & Styled Console UX

**Feature Branch**: `004-console-styling-ux`
**Created**: 2025-12-30
**Status**: Draft
**Input**: User description: "Phase III: Intelligent Features with Professional Console Styling..."

## 1. User Problem

The application currently lacks both the advanced functionality required for effective task management (like deadlines and recurring tasks) and the professional presentation expected of a quality CLI tool. This makes it difficult for users to manage time-sensitive or repeating tasks and hard to parse information at a glance.

This feature will solve both problems by introducing **intelligent features** and a **professional console UX** simultaneously.

## 2. User Scenarios & Testing *(mandatory)*

### User Story 1: Manage Time-Sensitive Tasks with Clear Visuals (P1)

As a user, I want to set due dates for my tasks and see them clearly highlighted, especially when overdue, so I can effectively prioritize and manage my deadlines.

**Independent Test**:
1. Create a task with a due date in the future.
2. Create a task with a due date in the past.
3. List the tasks and verify that both are displayed in an aligned `Due Date` column, with the overdue task visually distinct (e.g., different color, `⏰` symbol).

**Acceptance Scenarios**:
- **Given** I add a task with a due date "2025-12-31", **When** I list my tasks, **Then** the due date is displayed in a formatted, aligned column.
- **Given** a task's due date has passed, **When** I list my tasks, **Then** the task's entire row or due date is styled in a warning color (e.g., yellow) to indicate it is overdue.
- **Given** I update a task to add a due date, **When** I list it, **Then** the new due date is visible and correctly formatted.

---

### User Story 2: Automate Recurring Tasks (P2)

As a user, I want to create tasks that repeat on a schedule (e.g., weekly) so that I don't have to manually re-create them.

**Independent Test**:
1. Create a task with a "weekly" recurrence rule and a due date.
2. Mark the task as complete.
3. List the tasks and verify that the original task is marked complete, and a new, identical task has been created with a due date 7 days after the original.

**Acceptance Scenarios**:
- **Given** I create a task with `--recurrence weekly`, **When** I view it in the list, **Then** it is marked with a recurrence symbol (e.g., `🔁`).
- **Given** a weekly recurring task due today is marked complete, **When** I list tasks again, **Then** a new pending task exists with a due date of 7 days from now.
- **Given** a non-recurring task is marked complete, **When** I list tasks, **Then** no new task is created.

---

### User Story 3: Use a Polished and Readable Interface (P1)

As a user, I want all output from the application to be structured, styled, and aligned, so that the application feels like a professional tool and I can read the information without cognitive friction.

**Independent Test**:
1. Run various commands (`add`, `list`, `update` with success, `update` with error).
2. Verify that every command's output has a consistent header and separator.
3. Verify that the task list is always rendered as an aligned table.
4. Verify success and error messages are visually distinct from each other and from normal output.

**Acceptance Scenarios**:
- **Given** any command is run, **When** output is produced, **Then** it is prefixed with a styled header (e.g., `[ TASKS ]`) and a separator line.
- **Given** the `list` command is run, **When** tasks are displayed, **Then** they appear in a table with aligned columns for `ID`, `Status`, `Priority`, `Due Date`, `Title`, and `Tags`.
- **Given** a task is successfully added, **When** a confirmation is shown, **Then** it is styled as a success message (e.g., `✔ Success: ...` in green).
- **Given** an invalid task ID is used, **When** an error is shown, **Then** it is styled as an error message (e.g., `✖ Error: ...` in red).

## 3. Requirements *(mandatory)*

### Intelligent Feature Requirements

- **FR-001**: The `Task` model MUST be extended to include an optional `due_date` (datetime object) and an optional `recurrence_rule` (e.g., 'daily', 'weekly').
- **FR-002**: The `add` and `update` commands MUST be extended to allow setting `due_date` and `recurrence_rule`.
- **FR-003**: When a recurring task is marked as complete, the system MUST automatically generate the next instance of that task with an appropriately advanced due date.

### Professional Styling Requirements

- **FR-004**: A centralized styling module (e.g., `theme.py`) MUST be created to manage all ANSI codes and symbols.
- **FR-005**: All command outputs MUST be rendered through a standardized function that applies headers, separators, and appropriate styling.
- **FR-006**: The task list MUST be rendered in a tabular format with consistently aligned columns. Text that exceeds column width MUST be gracefully truncated (e.g., with `...`).
- **FR-007**: Specific symbols MUST be used for:
    - Status: `✔` (complete) vs. ` ` (pending)
    - Priority: `H`/`M`/`L`
    - Recurrence: `🔁`
    - Due Date: `⏰` (if a due date is set)
- **FR-008**: Specific colors MUST be used for:
    - High Priority & Errors: Red
    - Overdue & Medium Priority: Yellow
    - Completed & Success: Green
- **FR-009**: All styling MUST gracefully degrade on terminals that do not support it.

### General Requirements

- **FR-010**: All existing functionality from previous phases must be preserved and integrated with the new features and styling.

## 4. Key Entities & Assumptions

### Key Entities

- **Task**:
    - **Existing Attributes**: `id`, `title`, `description`, `status`, `priority`, `tags`
    - **New Attributes**:
        - `due_date: Optional[datetime]`
        - `recurrence_rule: Optional[str]`

### Assumptions

- **Console-Only Reminders**: The requirement for "reminders" will be fulfilled via in-console styling for overdue tasks (e.g., color and symbols), not via system notifications. This adheres to the project's "console-only" constraint.

## 5. Success Criteria *(mandatory)*

- **SC-001**: Users can successfully create, update, and view tasks with due dates and recurrence rules.
- **SC-002**: The application automatically handles the lifecycle of recurring tasks upon completion.
- **SC-003**: The entire console output is visually coherent, with aligned tables and consistent headers for all commands.
- **SC-004**: Users can instantly identify a task's status, priority, and urgency (overdue) from the styled `list` view.
- **SC-005**: All success, error, and informational messages are clearly distinguishable.
- **SC-006**: The application remains fully functional and readable in a monochrome terminal.
