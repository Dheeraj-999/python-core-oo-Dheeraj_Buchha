# Separating Runtime and Developer Dependencies

## Problem Description

Declare `requests` as a runtime dependency and `pytest`, `ruff`, and `mypy`
as an optional `dev` extra. Compare a plain project install with an install
that includes the extra.

## Industry Scenario

A production container became unnecessarily large because test and lint
tools were installed alongside application dependencies.

## Dependency Declaration

```toml
[project]
dependencies = ["requests>=2.32,<3"]

[project.optional-dependencies]
dev = ["pytest>=9", "ruff>=0.17", "mypy>=2.4"]
```

## Manual Comparison

Use a fresh virtual environment for each install:

```bash
python -m venv .venv-runtime
.venv-runtime/bin/python -m pip install .
.venv-runtime/bin/python -m pip list --format=freeze

python -m venv .venv-dev
.venv-dev/bin/python -m pip install ".[dev]"
.venv-dev/bin/python -m pip list --format=freeze
```

On Windows, use `.venv-runtime\Scripts\python.exe` and
`.venv-dev\Scripts\python.exe` in place of `bin/python`.

The comparison command builds both environments temporarily and prints the
pytest counts:

```bash
uv run compare-install-modes
```

## Sample Output

```text
0
1
```

## Concepts Used

- Runtime dependencies in `[project].dependencies`
- Optional extras in `[project.optional-dependencies]`
- Clean environments for comparing install modes
- Lean production installations

## Learning Outcome

Learned to keep application requirements separate from test, lint, and type
checking tools.
