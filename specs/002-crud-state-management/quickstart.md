# Quickstart: Managing Tasks

This guide provides a quick overview of how to manage tasks using the new commands.

## Prerequisites

Ensure you have a `main.py` file and the application structure from Phase I-A.

## 1. Updating a Task

You can update a task's title, description, or both.

### Example: Update a task's title
First, add a task:
```bash
python main.py add "My first task" "A description"
```
> Task "My first task" added with ID 1.

Now, update its title:
```bash
python main.py update 1 --title "My updated task title"
```
> Task 1 updated successfully.

List the tasks to see the change:
```bash
python main.py list
```
> 1: My updated task title - A description [incomplete]

## 2. Deleting a Task

You can remove a task by its ID.

### Example: Delete a task
```bash
python main.py delete 1
```
> Task 1 deleted successfully.

List the tasks to confirm deletion:
```bash
python main.py list
```
> (No tasks to show)

## 3. Marking a Task as Complete

Toggle a task's status to complete.

### Example: Complete a task
Add a task:
```bash
python main.py add "Finish the report" "Submit by EOD"
```
> Task "Finish the report" added with ID 1.

Mark it as complete:
```bash
python main.py complete 1
```
> Task 1 marked as complete.

List the tasks to see the new status:
```bash
python main.py list
```
> 1: Finish the report - Submit by EOD [complete]

## 4. Marking a Task as Incomplete

If you made a mistake, you can mark a task as incomplete again.

### Example: Un-complete a task
```bash
python main.py uncomplete 1
```
> Task 1 marked as incomplete.

List the tasks to see the status change:
```bash
python main.py list
```
> 1: Finish the report - Submit by EOD [incomplete]
