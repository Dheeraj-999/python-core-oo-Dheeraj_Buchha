"""Compare package installations with and without the dev extra."""

import os
import subprocess
import sys
import tempfile
import venv
from pathlib import Path


def environment_python(environment: Path) -> Path:
    """Return the Python executable for an environment."""
    if os.name == "nt":
        return environment / "Scripts" / "python.exe"
    return environment / "bin" / "python"


def installed_pytest_count(python: Path) -> int:
    """Count pytest in pip's frozen package listing."""
    result = subprocess.run(
        [str(python), "-m", "pip", "list", "--format=freeze"],
        check=True,
        capture_output=True,
        text=True,
    )
    return sum(
        package.partition("==")[0].lower() == "pytest"
        for package in result.stdout.splitlines()
    )


def main() -> None:
    """Install plain and dev variants in separate temporary environments."""
    project = Path(__file__).resolve().parents[2]
    with tempfile.TemporaryDirectory(prefix="dependency-modes-") as temporary:
        root = Path(temporary)
        counts: list[int] = []

        # Independent environments prevent the second install from inheriting
        # developer tools that were absent from the production installation.
        for name, extra in (("runtime", ""), ("developer", "[dev]")):
            environment = root / name
            venv.EnvBuilder(with_pip=True).create(environment)
            python = environment_python(environment)
            subprocess.run(
                [
                    str(python),
                    "-m",
                    "pip",
                    "install",
                    f"{project}{extra}",
                ],
                check=True,
                stdout=subprocess.DEVNULL,
            )
            counts.append(installed_pytest_count(python))

        if counts != [0, 1]:
            raise RuntimeError(f"Expected pytest counts [0, 1], got {counts}")
        print(*counts, sep="\n")


if __name__ == "__main__":
    main()
