# Quickstart: Organizing Your Tasks

This guide shows how to use the new features for organizing, filtering, and sorting your tasks.

## 1. Adding Tasks with Priority and Tags

You can now add `priority` and `tags` when creating a task.

### Example
```bash
# Add a high-priority task with tags
python main.py add "Deploy the application to production" --priority High --tags "release,backend,critical"
```
> Task "Deploy the application to production" added with ID 1.

```bash
# Add another task with default priority (Medium)
python main.py add "Write documentation" --tags "docs"
```
> Task "Write documentation" added with ID 2.


## 2. Updating a Task's Priority and Tags

You can change the priority and tags of an existing task using the `update` command.

### Example
```bash
# Change the priority of task 2
python main.py update 2 --priority Low
```
> Task 2 updated successfully.

```bash
# Update the tags for task 1
python main.py update 1 --tags "release,backend,critical,done"
```
> Task 1 updated successfully.


## 3. Searching, Filtering, and Sorting Tasks

The `list` command is now much more powerful.

### Example: Searching
```bash
# Search for tasks containing the keyword "documentation"
python main.py list --search "documentation"
```
> 2: [Low] Write documentation - [docs] [incomplete]

### Example: Filtering
```bash
# Filter for all high-priority tasks
python main.py list --priority High
```
> 1: [High] Deploy the application to production - [release,backend,critical,done] [incomplete]

```bash
# Filter for all tasks tagged with "backend"
python main.py list --tags "backend"
```
> 1: [High] Deploy the application to production - [release,backend,critical,done] [incomplete]

### Example: Sorting
```bash
# Sort all tasks by their title
python main.py list --sort-by title
```
> 1: [High] Deploy the application to production - [release,backend,critical,done] [incomplete]
> 2: [Low] Write documentation - [docs] [incomplete]

### Example: Combining Filters and Sorting
```bash
# Find all incomplete tasks tagged 'backend' and sort them by priority
python main.py list --status incomplete --tags "backend" --sort-by priority
```
> 1: [High] Deploy the application to production - [release,backend,critical,done] [incomplete]
