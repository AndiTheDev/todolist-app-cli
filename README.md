# To-Do List App (Command Line)

A simple command-line to-do list app built with Python. It uses a class-based design and stores tasks in a JSON file, so your tasks are still there after you close the program.

## Features

- Add a task
- Show all tasks (with done / not done status)
- Mark a task as complete
- Delete a task
- Tasks saved automatically to `tasks.json`
- Permanent task IDs (deleting a task does not renumber the others)
- Handles invalid input, empty titles, missing files, and corrupted JSON

## Requirements

- Python 3.8 or newer
- No external libraries (only `json` and `os` from the standard library)

## How to Run

```bash
python todo.py
```

If your file has a different name, use that name instead of `todo.py`.

## Usage

```
==== WELCOME TO TODOLIST-APP ====

1. Add task
2. Delete task
3. Complete task
4. Show all tasks
q. Quit
Enter the options:
```

Example of "Show all tasks":

```
[x] 1. Study Python
[ ] 3. Study English
```

`[x]` means done, `[ ]` means not done. The number is the task ID. IDs never change, so ID 2 is gone for good after you delete it.

## Project Structure

```
.
├── todo.py       # main program (Task class, TodoList class, menu)
├── tasks.json    # created automatically on first save
└── README.md
```

## How It Works

- **`Task`**: holds one task (`id`, `title`, `done`). It converts itself to and from a dictionary with `to_dict()` and `from_dict()`.
- **`TodoList`**: manages all tasks. It handles `add`, `complete`, `delete`, `list_all`, `save`, and `load`.
- **Storage**: JSON can't store custom objects, so tasks are converted to dictionaries when saving and back to `Task` objects when loading.
- **IDs**: a new task gets `max existing ID + 1`, so IDs continue correctly after a restart.

Data format in `tasks.json`:

```json
[
  {
    "id": 1,
    "title": "Study Python",
    "done": true
  }
]
```

## What I Learned

- Designing classes: nouns become classes, verbs become methods
- Reading and writing JSON files
- Converting between objects and dictionaries
- Handling edge cases and bad user input
- Why IDs should be stable instead of list positions

## Possible Improvements

- Due dates and priorities
- Edit a task's title
- Filter pending or completed tasks
- Back up a corrupted `tasks.json` instead of overwriting it
- Store a `next_id` counter so deleted IDs are never reused

## Author

Andi
