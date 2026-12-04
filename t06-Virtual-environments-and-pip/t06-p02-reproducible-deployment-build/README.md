# Reproducible Build for Deployment

## Problem Description

Install the project's direct requirements into a fresh environment, freeze
the exact resolved versions, install that frozen file into a second fresh
environment, and compare the resulting package lists.

## Industry Scenario

An application works on a developer's laptop but fails on a server because
the two environments resolved different package versions.

## Reproduce the Build

The script creates two temporary virtual environments, installs
`requirements.in` into the first, writes its exact `pip freeze` output to
`requirements.txt`, installs that file into the second, and compares both
frozen package lists.

```bash
uv run compare-environments
```

The temporary environments are removed when the command exits. The committed
`requirements.txt` is the frozen result for the current Python 3.13
environment.

## Sample Output

```text
Environment package lists match (5 pinned packages).
```

## Manual Equivalent

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.in
python -m pip freeze > requirements.txt
python -m venv .venv2
.venv2/bin/python -m pip install -r requirements.txt
diff <(.venv/bin/python -m pip freeze) <(.venv2/bin/python -m pip freeze)
```

On Windows, use each environment's `Scripts\python.exe` instead of `bin/python`.

## Concepts Used

- Freezing resolved package versions
- Installing requirements into a fresh environment
- Comparing dependency snapshots
- Temporary environment cleanup

## Learning Outcome

Learned to make deployments repeatable by recording exact package versions
and verifying a clean installation against the original environment.
