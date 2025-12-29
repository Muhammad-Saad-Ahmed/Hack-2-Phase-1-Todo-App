# Research: Todo Organization & Usability Enhancements

This document outlines the key technical decisions made during the planning phase for this feature.

## 1. Priority Representation

**Decision**: Task priorities will be represented using a Python `enum.Enum`. An enumeration `Priority` will be created with members `HIGH`, `MEDIUM`, and `LOW`. The `Task` model will have a `priority` attribute of this enum type.

**Rationale**:
- **Type Safety**: Using an enum prevents assignment of invalid priority values (e.g., "urgent", "critical"), ensuring data integrity at the model level.
- **Clarity and Readability**: The code becomes more self-documenting (e.g., `task.priority == Priority.HIGH`).
- **Maintainability**: If priorities need to be changed or added in the future, the changes are centralized in the enum definition.
- **Default Value**: A default priority of `Priority.MEDIUM` will be assigned to new tasks if no priority is specified, as required by the spec.

**Alternatives Considered**:
- **Raw Strings**: Using strings like "High", "Medium", "Low" directly. This is error-prone, as typos or case-sensitivity issues could lead to bugs.
- **Integers**: Using integers (e.g., 1, 2, 3). While efficient, this makes the code less readable and requires a mapping from numbers to their meanings.

## 2. Multiple Tags Handling Strategy

**Decision**: A `list` of strings will be used to store tags associated with a task. The `Task` model will have a `tags` attribute, which will be a list.

**Rationale**:
- **Simplicity**: A list of strings is the most straightforward and Pythonic way to represent a collection of tags.
- **Flexibility**: It easily accommodates tasks with no tags, one tag, or multiple tags.
- **Ease of Use**: Adding, removing, and iterating over tags is simple with standard list operations.

**Alternatives Considered**:
- **Set of Strings**: A `set` would automatically handle duplicate tags, but the order of tags is not preserved. For display purposes, preserving the order in which tags were added might be desirable. A list offers a good balance of simplicity and functionality.
- **Comma-separated String**: Storing tags as a single string (e.g., "work,personal"). This would require parsing and splitting the string every time the tags are accessed, adding unnecessary overhead.

## 3. Filter Composition

**Decision**: When multiple filters are applied simultaneously (e.g., by status, priority, and tags), they will be combined using logical `AND` a pproach.

**Rationale**:
- **Precision**: `AND` logic allows users to progressively narrow down their search to find a specific subset of tasks. This is the most common and expected behavior for multi-filter systems.
- **Predictability**: The behavior is easy for users to understand: "Show me tasks that are incomplete AND high-priority AND tagged 'work'."
- **Implementation**: It is straightforward to implement by chaining filter conditions.

**Alternatives Considered**:
- **`OR` Logic**: This would be less useful for finding specific tasks and could lead to confusing results (e.g., filtering by "High" priority OR "work" tag could return low-priority work tasks and high-priority personal tasks).
- **Complex Logic (User-defined AND/OR)**: Allowing users to build complex queries would add significant complexity to the UI and implementation, which is beyond the scope of this console-based application.

## 4. Sorting Precedence Rules

**Decision**: The application will support sorting by a single key at a time. The user will specify one criterion to sort by (e.g., `priority`, `title`). There will be no multi-level sorting (e.g., sort by priority, then by title).

**Rationale**:
- **Simplicity**: This approach keeps both the user command interface and the implementation simple and manageable for a console application.
- **Meets Requirements**: It directly satisfies the requirements outlined in the spec without adding unnecessary complexity.
- **User Experience**: For a console app, single-key sorting is clear and effective.

**Alternatives Considered**:
- **Multi-level Sorting**: Allowing users to specify a primary and secondary sort key (e.g., `sort by priority, then title`). While powerful, this would require a more complex command syntax and sorting implementation, which is not necessary for the current scope.
