# Implementation Plan: Intelligent & Styled Console UX

**Branch**: `004-console-styling-ux` | **Date**: 2025-12-30 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/004-console-styling-ux/spec.md`

## Summary

This plan details the implementation of both **intelligent features** (due dates, recurrence) and a **professional console UX** overhaul. The `Task` model will be extended, and the service layer will be updated to handle the new business logic. A new rendering sub-system will be introduced to provide a consistent, styled, and readable output for all commands, completely separating presentation from application logic.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: `datetime` from the standard library.
**Storage**: In-memory Python list.
**Testing**: Manual visual inspection of console output and validation of new feature logic.
**Target Platform**: Local machine console/terminal.
**Project Type**: Single project (CLI application).
**Constraints**: Must not use external libraries. All styling must degrade gracefully. Core logic changes for features must be separated from presentation changes.

## Project Structure

### Documentation (this feature)

```text
specs/004-console-styling-ux/
├── plan.md              # This file
├── research.md          # Key technical decisions
├── contracts/           # The styling contract
│   └── styling-contract.md
└── tasks.md             # (To be created by /sp.tasks)
```

### Source Code (repository root)
```text
src/
├── models/
│   └── task.py
├── services/
│   └── task_service.py
├── cli/
│   ├── todo_app.py
│   ├── theme.py
│   └── renderer.py
└── lib/
```

**Structure Decision**:
- `src/models/task.py`: Will be updated to include `due_date` and `recurrence_rule`.
- `src/services/task_service.py`: Will be updated to handle the logic for recurring tasks.
- `src/cli/theme.py`: New file to centralize all styling constants (ANSI codes, symbols).
- `src/cli/renderer.py`: New file to handle all output rendering (tables, headers, messages).
- `src/cli/todo_app.py`: Will be refactored to delegate all `print` calls to the new renderer, separating logic from presentation.