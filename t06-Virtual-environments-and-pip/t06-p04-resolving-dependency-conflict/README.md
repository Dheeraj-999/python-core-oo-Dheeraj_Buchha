# Resolving a Dependency Conflict

## Problem Description

Install two local SDKs with incompatible urllib3 requirements, inspect the
result with `pip check`, then upgrade the legacy SDK to a compatible release
and apply a constraints file.

## Industry Scenario

Two internal SDKs require incompatible versions of the same library, and
ignored resolver warnings have left the environment inconsistent.

## Reproduce the Conflict

- `packages/legacy-sdk` 1.0 requires `urllib3<2`.
- `packages/modern-sdk` 1.0 requires `urllib3>=2`.

The demo installs the legacy SDK first, then installs the modern SDK without
dependencies to reproduce the inconsistent environment. `pip check` reports
that modern-sdk's requirement is not met.

```bash
uv run demonstrate-conflict
```

## Resolve It

There is no urllib3 version satisfying both `<2` and `>=2`, so a constraints
file alone cannot repair the original SDK combination. The compatible
`legacy-sdk` 2.0 release changes its requirement to `urllib3>=2,<3`.
`constraints.txt` limits resolution to that supported major version, and
`pip check` then reports no broken requirements.

```text
No broken requirements found.
```

The demo uses a temporary virtual environment and removes it when finished.

## Concepts Used

- Package metadata and transitive dependencies
- `pip check` for installed-environment consistency
- Constraints files
- Upgrading an incompatible dependency rather than forcing an impossible pin
- Isolated reproductions

## Learning Outcome

Learned to inspect dependency metadata and resolve the root incompatibility;
constraints can narrow versions but cannot make contradictory ranges overlap.
