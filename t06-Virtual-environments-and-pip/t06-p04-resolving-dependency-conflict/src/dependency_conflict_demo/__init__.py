"""Reproduce an incompatible SDK dependency set and apply its real fix."""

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


def run(python: Path, *arguments: str) -> subprocess.CompletedProcess[str]:
    """Run a command inside the isolated environment and capture its output."""
    return subprocess.run(
        [str(python), *arguments],
        capture_output=True,
        check=False,
        text=True,
    )


def install(python: Path, *arguments: str) -> None:
    """Install package arguments with pip, surfacing any installation failure."""
    result = run(python, "-m", "pip", "install", *arguments)
    if result.returncode:
        raise RuntimeError(result.stderr or result.stdout)


def main() -> None:
    """Demonstrate the inconsistent set, then upgrade and verify the fix."""
    project = Path(__file__).resolve().parents[2]
    packages = project / "packages"
    with tempfile.TemporaryDirectory(prefix="pip-conflict-") as temporary:
        environment = Path(temporary) / "venv"
        venv.EnvBuilder(with_pip=True).create(environment)
        python = environment_python(environment)

        install(python, str(packages / "legacy-sdk"))
        install(python, "--no-deps", str(packages / "modern-sdk"))
        conflict = run(python, "-m", "pip", "check")
        if conflict.returncode == 0 or "urllib3" not in conflict.stdout:
            raise RuntimeError(
                f"Expected pip check to detect the conflict: {conflict.stdout}"
            )
        print(conflict.stdout.strip())

        # A constraint cannot satisfy both ranges; upgrade the legacy SDK first.
        install(
            python,
            "--constraint",
            str(project / "constraints.txt"),
            "--upgrade",
            str(packages / "legacy-sdk-v2"),
            str(packages / "modern-sdk"),
        )
        resolved = run(python, "-m", "pip", "check")
        if resolved.returncode:
            raise RuntimeError(resolved.stdout or resolved.stderr)
        print(resolved.stdout.strip())


if __name__ == "__main__":
    main()
