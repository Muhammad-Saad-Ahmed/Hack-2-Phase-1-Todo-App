# Research: CRUD Completion & Task State Management

This document outlines the key technical decisions made during the planning phase for this feature.

## 1. Handling of Invalid Task IDs

**Decision**: When a user attempts to perform an operation (update, delete, toggle completion) on a task ID that does not exist in the in-memory store, the system will display a clear and graceful error message to the console: "Task not found."

**Rationale**:
- This provides immediate, understandable feedback to the user without crashing the application.
- It aligns with the acceptance criteria defined in the feature specification for handling invalid operations.
- It is a standard and expected behavior for CLI applications.

**Alternatives Considered**:
- **Raising an exception and terminating**: This would provide a poor user experience.
- **Silently failing**: This would leave the user confused about whether the operation succeeded.

## 2. State Update Strategy

**Decision**: The application will use a direct mutation strategy for updating task state. When a task is modified (e.g., its title is updated or its status is toggled), the existing `Task` object within the in-memory list will be updated directly with the new values.

**Rationale**:
- **Efficiency**: For in-memory data structures, direct mutation is the most performant approach as it avoids the overhead of creating a new list or new task objects for simple updates.
- **Simplicity**: The implementation is straightforward and easy to reason about, which aligns with the project's current phase.
- **Consistency**: Builds upon the existing in-memory storage pattern from Phase I-A.

**Alternatives Considered**:
- **Immutable Updates (Replacement)**: Creating a new list with the updated task object. While this is a common pattern in functional programming and state management libraries (like Redux), it adds unnecessary complexity and overhead for a simple in-memory CLI application. This strategy would be more appropriate if we were using a framework that relies on immutability for change detection.
