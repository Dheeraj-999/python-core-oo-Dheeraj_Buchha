# Fixing a Circular Import in a Banking Package

## Problem Description

Reproduce the import failure caused when `bank.accounts` and
`bank.transactions` import each other, then fix the dependency cycle in two
ways:

1. Move the shared `Transaction` type to `bank.types`.
2. Keep the two types in their own modules and use `typing.TYPE_CHECKING`
   with postponed, string-form annotations for type-only dependencies.

Both corrected approaches import without error and pass mypy.

## Industry Scenario

A banking service fails during startup after an accounts/transactions
refactor creates a circular import. The package needs a clear dependency
direction without losing useful type annotations.

## Reproduce the Original Failure

```bash
uv run --directory t05-p05-banking-circular-import python examples/reproduce_cycle.py
```

The script launches the intentionally broken example package in a separate
process and reports its `ImportError`. The broken modules are isolated under
`examples/before/` and are not part of the importable package.

## Corrected Implementations

### A. Extract the Shared Type

`bank.types.Transaction` contains the shared model. `bank.accounts` imports
that model, and `bank.transactions` depends on accounts to post it; neither
module imports the other in a cycle.

```bash
uv run --directory t05-p05-banking-circular-import python -c "import bank.accounts; print('OK')"
```

### B. Use Type-Only Imports

`bank.type_checking_solution.accounts` and
`bank.type_checking_solution.transactions` import the other model only when
type checking. Postponed annotations keep those names out of runtime import
execution.

```bash
uv run --directory t05-p05-banking-circular-import python -c "from bank.type_checking_solution import Account, Transaction; print('OK')"
uv run --directory t05-p05-banking-circular-import --group dev mypy src
```

## Preferred Fix

The extracted shared type is preferred for this example. It gives the runtime
package a straightforward dependency direction and keeps `bank.accounts`
working with a normal import. `TYPE_CHECKING` is useful when types genuinely
need to reference each other, but it can conceal architectural cycles if
runtime behavior also starts depending on the opposite module.

## Concepts Used

- Circular import diagnosis
- Shared model modules and dependency direction
- `typing.TYPE_CHECKING`
- Postponed annotations
- Isolated failure reproduction and mypy validation

## Learning Outcome

Learned to break import cycles by extracting shared types or by keeping
annotation-only imports out of runtime execution.
