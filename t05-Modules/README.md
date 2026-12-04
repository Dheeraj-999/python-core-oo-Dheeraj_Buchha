# Topic 5 — Modules

## Focus

Organizing reusable code into modules and packages, importing public APIs,
guarding command-line entry points, and loading configured modules dynamically.

## Problems

| # | Problem | Module Focus | Difficulty |
| - | ------- | ------------ | ---------- |
| 5.1 | [Signup Form Validators Module](t05-p01-signup-form-validators/) | Reusable modules and imports | Easy |
| 5.2 | [Logistics Unit Conversion Module](t05-p02-logistics-unit-conversion/) | Constants and `__name__` guard | Easy |
| 5.3 | [E-Commerce Toolkit Package Layout](t05-p03-ecommerce-toolkit/) | Packages, public API and relative imports | Intermediate |
| 5.4 | [Payment Provider Loader from Configuration](t05-p04-payment-provider-loader/) | Dynamic imports with `importlib` | Intermediate |
| 5.5 | [Fixing a Circular Import in a Banking Package](t05-p05-banking-circular-import/) | Dependency direction and type-only imports | Hard |

## Module Design Patterns

| Need | Module feature | Example in this topic |
| ---- | -------------- | --------------------- |
| Share behavior between applications | Importable modules | Signup validators |
| Reuse code and run it as a command | Main guard | Logistics unit conversion |
| Organize a growing library | Packages and relative imports | E-commerce toolkit |
| Select integrations from settings | Dynamic imports | Payment providers |
| Resolve cyclic dependencies | Shared types or `TYPE_CHECKING` | Banking package |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t05-p02-logistics-unit-conversion
uv run python -m logistics.units 5 km
```

## Learning Outcomes

- Separate shared functionality into importable modules.
- Prevent command-line behavior from running during imports.
- Expose a clear public API from a package.
- Load only the configured integration with `importlib`.
- Break import cycles while preserving static type checking.
