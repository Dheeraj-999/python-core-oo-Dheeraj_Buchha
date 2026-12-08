# Application Configuration Loader

## Problem Description

Create `Config(host="localhost", port=8080, debug=False, tags=[])` with
`from_dict`, `to_json()` using `asdict`, and field replacement using
`dataclasses.replace`. `from_dict` ignores unknown keys and logs a warning.

## Industry Scenario

A service loads its configuration from JSON delivered by a config server. Extra
unknown keys appear after upgrades and must not crash the service.

## Design

- Defaults make every field optional.
- `fields(cls)` discovers the accepted keys instead of hard-coding them.
- Unknown keys are logged with `logger.warning` and skipped.
- `to_json()` uses `asdict()` for a clean dictionary conversion.
- `replace(config, debug=True)` creates a new config without mutating the old one.

## Sample Input

```python
text = '{"host": "prod.db", "port": 5432, "extra": 1}'
cfg = Config.from_dict(json.loads(text))
print(cfg)
print(replace(cfg, debug=True).debug)
```

## Sample Output

```text
WARNING: ignoring unknown config keys: extra
Config(host='prod.db', port=5432, debug=False, tags=[])
True
```

## Concepts Used

- Default values and `default_factory`
- `dataclasses.fields`
- `dataclasses.asdict`
- `dataclasses.replace`
- Forward-compatible configuration parsing
- Logging warnings

## How to Run

```bash
cd t10-Dataclasses/t10-p04-application-config-loader
uv run config-demo
```

## Learning Outcome

Learned to load configuration safely across versions and copy records with
targeted changes instead of mutating shared state.
