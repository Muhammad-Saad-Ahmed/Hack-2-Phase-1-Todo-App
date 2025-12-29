# CLI Contract: Organization & Usability Enhancements

This document defines the extended command-line interface for the new organization and usability features.

## Command Overview

| Command | Description                                                                   |
|---------|-------------------------------------------------------------------------------|
| `add`   | Extended to support setting `priority` and `tags` during task creation.       |
| `update`| Extended to support updating `priority` and `tags`.                           |
| `list`  | Extended to support searching, filtering, and sorting the task list.          |

---

## 1. `add` (Extended)

Creates a new task with optional priority and tags.

### Syntax
```
python main.py add "<title>" [--description "<desc>"] [--priority <level>] [--tags <tag1,tag2,...>]
```

### Arguments & Options

| Name            | Type    | Description                                             | Required |
|-----------------|---------|---------------------------------------------------------|----------|
| `title`         | String  | The title of the task.                                  | Yes      |
| `--description` | String  | The description of the task.                            | No       |
| `--priority`    | String  | Priority level (`High`, `Medium`, `Low`). Defaults to `Medium`. | No       |
| `--tags`        | String  | Comma-separated list of tags.                           | No       |

### Success Output
```
Task "<title>" added with ID <id>.
```

### Error Output
```
Error: Invalid priority level. Must be one of High, Medium, Low.
```

---

## 2. `update` (Extended)

Updates an existing task's priority and/or tags, in addition to title and description.

### Syntax
```
python main.py update <id> [--title "..."] [--description "..."] [--priority <level>] [--tags <tag1,tag2,...>]
```

### Arguments & Options
*(Includes existing `update` options plus the following)*

| Name         | Type   | Description                                       | Required |
|--------------|--------|---------------------------------------------------|----------|
| `--priority` | String | New priority level (`High`, `Medium`, `Low`).       | No       |
| `--tags`     | String | A new comma-separated list of tags (replaces all existing tags). | No       |

---

## 3. `list` (Extended)

Lists tasks with powerful new options for searching, filtering, and sorting.

### Syntax
```
python main.py list [--search "<keyword>"] [--status <status>] [--priority <level>] [--tags <tag1,tag2,...>] [--sort-by <key>]
```

### Options

| Name              | Type   | Description                                                              |
|-------------------|--------|--------------------------------------------------------------------------|
| `--search`        | String | A keyword to search for in task titles and descriptions.                 |
| `--status`        | String | Filter by status (`complete` or `incomplete`).                           |
| `--priority`      | String | Filter by priority level (`High`, `Medium`, `Low`).                        |
| `--tags`          | String | Filter by a comma-separated list of tags (tasks must have all specified tags). |
| `--sort-by`       | String | Sort the list by a key (`priority`, `title`).                            |

*Note: All filter options can be combined and are applied with AND logic.*

### Success Output
The command will display a list of tasks that match the specified criteria, sorted as requested.
```
1: [High] Task Title 1 - Description 1 [work, backend] [incomplete]
2: [Medium] Task Title 2 - Description 2 [personal] [incomplete]
...
```

### Error Output
```
Error: Invalid filter/sort key.
No tasks match the specified criteria.
```
