# Topic 6 — Virtual Environments and pip

## Focus

Creating isolated environments, freezing exact versions, separating runtime
and development dependencies, resolving package conflicts, and auditing
hash-locked installs.

## Problems

| # | Problem | Environment Focus | Difficulty |
| - | ------- | ----------------- | ---------- |
| 6.1 | [New Developer Onboarding Environment](t06-p01-new-developer-onboarding-environment/) | Project isolation and interpreter verification | Easy |
| 6.2 | [Reproducible Build for Deployment](t06-p02-reproducible-deployment-build/) | Freezing and comparing dependency sets | Easy |
| 6.3 | [Separating Runtime and Developer Dependencies](t06-p03-runtime-and-dev-dependencies/) | Optional development dependencies | Intermediate |
| 6.4 | [Resolving a Dependency Conflict](t06-p04-resolving-dependency-conflict/) | `pip check`, constraints and compatible upgrades | Intermediate |
| 6.5 | [Supply-Chain Security Audit and Hash-Locked Install](t06-p05-supply-chain-security-audit/) | Vulnerability audits and artifact hashes | Hard |

## Environment Management Patterns

| Need | Tool or practice | Example in this topic |
| ---- | ---------------- | --------------------- |
| Isolate one project's packages | `venv` | Developer onboarding |
| Recreate a known dependency set | `pip freeze` and requirements files | Deployment build |
| Keep production installs lean | Optional `dev` extra | Runtime and developer dependencies |
| Diagnose incompatible packages | `pip check` and constraints | SDK conflict |
| Verify versions and artifacts | `pip-audit` and `--require-hashes` | Supply-chain audit |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t06-p01-new-developer-onboarding-environment
uv run onboarding-environment --venv .venv
```

## Learning Outcomes

- Isolate project dependencies and confirm the selected interpreter.
- Rebuild equivalent environments from frozen package versions.
- Install development tools only when needed.
- Resolve dependency metadata conflicts at their source.
- Audit package versions and enforce hash-checked deployment installs.
