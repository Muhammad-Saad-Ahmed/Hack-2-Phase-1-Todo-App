# Research: Professional Console Styling

This document outlines the key technical decisions for implementing a professional console UI.

## 1. ANSI Color Usage Strategy

**Decision**: A centralized theme module, `src/cli/theme.py`, will be created to manage all console styling. This module will contain constants for ANSI escape codes for colors (e.g., `GREEN`, `RED`, `YELLOW`) and styles (e.g., `BOLD`, `RESET`).

**Rationale**:
- **Centralization**: Consolidates all styling definitions in one place, making it easy to maintain and update the application's visual theme.
- **Consistency**: Ensures that colors are used consistently for different UI elements (e.g., success messages are always green).
- **Fallback-Safe**: The theme module will include a mechanism to disable color output (e.g., via an environment variable or a global flag), ensuring that the output is readable on terminals that do not support ANSI colors.

**Alternatives Considered**:
- **Hardcoding ANSI codes**: Dispersing ANSI codes throughout the codebase would make maintenance difficult and lead to inconsistencies.
- **External Library**: Using a library like `rich` or `colorama`. While powerful, this is disallowed by the project constraint to use only the Python standard library.

## 2. Overdue Task Detection Logic

**Decision**: The styling for overdue tasks will not be implemented in this phase.

**Rationale**: The `Task` model, as defined in previous phases and extended for Phase II, does not include a `due_date` attribute. Without a due date, it is impossible to determine if a task is overdue. This functionality will be deferred until a future phase that introduces due dates.

## 3. Symbol Selection and Meaning

**Decision**: A consistent set of symbols will be used to convey information compactly. These will also be defined in the `theme.py` module.

- **Status**:
    - `[✔]` or `✅`: Completed task
    - `[ ]` or `🔳`: Pending task
- **Priority**:
    - `(H)` or `🔥`: High priority
    - `(M)` or `🔹`: Medium priority
    - `(L)` or `▫️`: Low priority

**Rationale**:
- **Scannability**: Symbols allow users to quickly parse the status and priority of tasks without reading text.
- **Consistency**: Defining these in a central theme module ensures they are used consistently everywhere.

## 4. Width Handling for Long Text

**Decision**: To maintain a clean, aligned table structure in the `list` view, text in columns will be truncated if it exceeds a defined maximum width.

- **Title Width**: Max 50 characters.
- **Description Width**: Max 80 characters (when displayed).
- **Tags Width**: Max 30 characters.

Longer strings will be appended with `...`.

**Rationale**:
- **Layout Stability**: Prevents long text from breaking the table alignment, which is a core requirement of the feature.
- **Readability**: Ensures the console output remains clean and easy to read, even with verbose task details.

**Alternatives Considered**:
- **Text Wrapping**: Wrapping long text to the next line. This would complicate the table layout and make it harder to parse visually, especially for a simple console application. Truncation provides a better balance of information density and readability.
