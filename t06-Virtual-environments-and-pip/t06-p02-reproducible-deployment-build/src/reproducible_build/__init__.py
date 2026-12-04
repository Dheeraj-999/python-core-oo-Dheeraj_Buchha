"""Freeze dependencies and compare clean virtual environments."""

import os
import subprocess
import sys
import tempfile
import venv
from pathlib import Path


def environment_python(environment: Path) -> Path:
    """Return the Python executable for a platform-specific environment."""
    if os.name == "nt":
        return environment / "Scripts" / "python.exe"
    return environment / "bin" / "python"


def run_pip(python: Path, *arguments: str) -> str:
    """Run pip in the requested environment and return its standard output."""
    result = subprocess.run(
        [str(python), "-m", "pip", *arguments],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def main() -> None:
    """Generate an exact requirements file and verify it in a clean venv."""
    project = Path(__file__).resolve().parents[2]
    input_file = project / "requirements.in"
    frozen_file = project / "requirements.txt"

    with tempfile.TemporaryDirectory(prefix="repro-build-") as temporary:
        root = Path(temporary)
        first_environment = root / "source"
        second_environment = root / "fresh"
        venv.EnvBuilder(with_pip=True).create(first_environment)
        first_python = environment_python(first_environment)

        # Freeze the complete resolved graph, not only the direct requirement.
        # The second environment is built exclusively from this snapshot.
        run_pip(first_python, "install", "-r", str(input_file))
        first_packages = run_pip(first_python, "freeze").splitlines()
        frozen_file.write_text(
            "\n".join(first_packages) + "\n",
            encoding="utf-8",
        )

        venv.EnvBuilder(with_pip=True).create(second_environment)
        second_python = environment_python(second_environment)
        run_pip(second_python, "install", "-r", str(frozen_file))
        second_packages = run_pip(second_python, "freeze").splitlines()

        if first_packages != second_packages:
            raise RuntimeError(
                f"Environment mismatch:\nsource={first_packages}\nfresh={second_packages}"
            )
        print(f"Environment package lists match ({len(first_packages)} pinned packages).")


if __name__ == "__main__":
    main()
