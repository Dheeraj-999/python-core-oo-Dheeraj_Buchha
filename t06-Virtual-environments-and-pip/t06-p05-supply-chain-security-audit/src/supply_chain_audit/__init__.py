"""Audit vulnerable and fixed dependency inputs and verify a hashed install."""

import os
import subprocess
import sys
import tempfile
import venv
from pathlib import Path


def environment_python(environment: Path) -> Path:
    """Return the Python executable for a temporary environment."""
    if os.name == "nt":
        return environment / "Scripts" / "python.exe"
    return environment / "bin" / "python"


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    """Run a command while capturing its output for explicit validation."""
    return subprocess.run(
        command,
        capture_output=True,
        check=False,
        text=True,
    )


def main() -> None:
    """Audit the old snapshot, audit the lock, and require hashes on install."""
    project = Path(__file__).resolve().parents[2]
    vulnerable_input = project / "examples" / "before" / "requirements.in"
    lock_file = project / "requirements.lock"

    vulnerable = run(
        [sys.executable, "-m", "pip_audit", "-r", str(vulnerable_input)]
    )
    vulnerable_report = vulnerable.stdout + vulnerable.stderr
    if vulnerable.returncode == 0 or "urllib3" not in vulnerable_report:
        raise RuntimeError(f"Expected a known urllib3 finding:\n{vulnerable_report}")
    print(vulnerable_report.strip())

    # The fixed lock is audited before it is trusted for installation.
    safe = run([sys.executable, "-m", "pip_audit", "-r", str(lock_file)])
    if safe.returncode:
        raise RuntimeError(safe.stdout + safe.stderr)
    print(safe.stdout.strip() or "No known vulnerabilities found")

    with tempfile.TemporaryDirectory(prefix="hash-locked-install-") as temporary:
        environment = Path(temporary) / "venv"
        venv.EnvBuilder(with_pip=True).create(environment)
        python = environment_python(environment)
        install = run(
            [
                str(python),
                "-m",
                "pip",
                "install",
                "--require-hashes",
                "-r",
                str(lock_file),
            ]
        )
        if install.returncode:
            raise RuntimeError(install.stdout + install.stderr)
        print("Hash-checked installation succeeded.")


if __name__ == "__main__":
    main()
