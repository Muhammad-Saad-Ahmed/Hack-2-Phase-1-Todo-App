# Research: Intelligent Features & Professional Console Styling

This document outlines the key technical decisions for the combined feature set.

## 1. Due Date Handling & Overdue Logic

**Decision**: The `due_date` will be stored as a `datetime.date` object. Overdue status will be determined dynamically by comparing the task's `due_date` to the current date (`date.today()`) at the time of rendering.

**Rationale**:
- **Native Date Objects**: Using Python's native `date` objects is robust and allows for reliable comparisons.
- **Dynamic Calculation**: Calculating overdue status at runtime ensures it's always accurate without needing to store an explicit "overdue" flag in the state.

## 2. Recurrence Logic

**Decision**: A simple string-based rule (e.g., 'daily', 'weekly') will be stored on the `Task` model. The `TaskService` will contain the logic to re-create a task. When a completed task has a recurrence rule, the service will create a new task with the same properties but an advanced due date.

**Rationale**:
- **Simplicity**: This approach is simple to implement and covers the core requirement without the complexity of a full cron-like scheduling system.
- **Decoupling**: The logic is contained within the service layer, keeping the `Task` model itself simple.

## 3. ANSI Color Usage Strategy

**Decision**: A centralized theme module, `src/cli/theme.py`, will manage all console styling, including ANSI escape codes for colors and styles.

**Rationale**:
- **Centralization & Consistency**: Ensures a consistent visual theme and easy maintenance.
- **Fallback-Safe**: Will include a mechanism to disable color, ensuring readability on all terminals.

## 4. Symbol Selection and Meaning

**Decision**: A consistent set of symbols will be used to convey information compactly, defined in `theme.py`.

- **Status**: `✔` (Completed), ` ` (Pending)
- **Priority**: `H` (High), `M` (Medium), `L` (Low)
- **Recurrence**: `🔁`
- **Due Date / Overdue**: `⏰`

## 5. Width Handling for Long Text

**Decision**: Task list columns will have fixed widths, and long text will be truncated with `...` to maintain layout stability.
