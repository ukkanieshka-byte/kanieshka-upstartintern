# taskcli

A fast, lightweight command-line task manager built with Python's standard library.

## Installation

Clone the repository and install it locally via `pip`:

```bash
git clone https://github.com
cd taskcli
pip install .
```

To install with `pytest` for development:

```bash
pip install -e ".[dev]"
```

## Usage

### Add a task
```bash
task add "Finish project report"
task add "Submit tax forms" --due 2026-12-15
```

### List and filter tasks
```bash
# List all tasks
task list

# Filter by status (pending or done)
task list --status pending
task list --status done

# Filter by due date
task list --due 2026-12-15

# Combine filters
task list --status pending --due 2026-12-15
```

### Complete a task
```bash
task done 1
```

### Delete a task
```bash
task delete 1
```

## Running Tests

Run the test suite using `pytest`:

```bash
pytest
```
https://github.com/ukkanieshka-byte/kanieshka-upstartintern/blob/9cfa40e5bdb1b0c87715f0f64d1003b7af59b94c/taskcli.py
https://github.com/ukkanieshka-byte/kanieshka-upstartintern/blob/9cfa40e5bdb1b0c87715f0f64d1003b7af59b94c/test_taskcli.py
https://github.com/ukkanieshka-byte/kanieshka-upstartintern/blob/9cfa40e5bdb1b0c87715f0f64d1003b7af59b94c/pyproject.toml
