# Supply-Chain Security Audit and Hash-Locked Install

## Problem Description

Audit a known-vulnerable dependency snapshot, upgrade it, compile a
hash-pinned lock file, install with `--require-hashes`, and add a CI audit
that fails when vulnerabilities are found.

## Industry Scenario

A security review requires production dependencies to be checked for known
vulnerabilities and installed only when their artifacts match recorded hashes.

## Audit Before and After the Upgrade

The vulnerable input under `examples/before/` pins urllib3 1.26.17, an
intentionally outdated version used only to demonstrate the audit. It is not
part of the production lock file.

```bash
uv run --group dev pip-audit -r examples/before/requirements.in
```

The production input pins requests and requires the fixed urllib3 2.x line.
Generate the complete transitive lock and artifact hashes with pip-tools:

```bash
uv run --group dev pip-compile --generate-hashes --output-file requirements.lock requirements.in
uv run --group dev pip-audit -r requirements.lock
```

## Hash-Checked Installation

Install the exact locked artifacts in a clean environment:

```bash
python -m venv .venv-audit
.venv-audit/bin/python -m pip install --require-hashes -r requirements.lock
```

On Windows, use `.venv-audit\Scripts\python.exe`.
`requirements.lock` must be regenerated from `requirements.in` whenever a
direct dependency changes.

The `audit-supply-chain` command runs the vulnerable audit, audits the safe
lock, and verifies a hash-required installation in a temporary environment:

```bash
uv run --group dev audit-supply-chain
```

## CI

The workflow in `.github/workflows/supply-chain-audit.yml` installs the
hash-locked production requirements and runs `pip-audit -r requirements.lock`.
The audit step exits non-zero if a known vulnerability is present, failing
the workflow.

## Concepts Used

- Vulnerability auditing with pip-audit
- Upgrading a vulnerable transitive dependency
- Hash-pinned lock files with pip-compile
- `pip install --require-hashes`
- CI enforcement for dependency security

## Learning Outcome

Learned to audit dependency versions, verify downloaded artifacts by hash,
and make security findings block CI instead of relying on manual review.
