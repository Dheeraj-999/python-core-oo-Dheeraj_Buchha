# New Developer Onboarding Environment

## Problem Description

Create a virtual environment for a project, install `requests` into it, and
prove that commands use the environment's Python interpreter rather than the
system interpreter.

## Industry Scenario

A new developer installs packages globally and breaks another project on the
same laptop. A dedicated virtual environment isolates this project's
dependencies.

## Setup

Create and activate the environment, then install the runtime package:

```bash
python -m venv .venv
# Linux or macOS
source .venv/bin/activate
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
python -m pip install requests
```

Run the verifier from the project directory:

```bash
uv run onboarding-environment --venv .venv
```

It creates `.venv` if it does not exist, installs `requests` into that
environment, verifies `sys.prefix != sys.base_prefix`, and prints the
environment's interpreter and package list.

## Sample Output

```text
...\project\.venv\Scripts\python.exe
Package            Version
------------------ -------
pip                24.x
requests           2.x
```

On Linux or macOS the interpreter path ends in `.venv/bin/python`.

## Concepts Used

- One virtual environment per project
- `venv` and the environment-specific Python executable
- Installing packages with `python -m pip`
- Distinguishing `sys.prefix` from `sys.base_prefix`

## Learning Outcome

Learned to isolate dependencies and verify that project commands run with
the intended interpreter.
