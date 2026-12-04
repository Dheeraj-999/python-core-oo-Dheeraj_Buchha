"""Create and verify an isolated project environment."""

import argparse
import subprocess
import sys
import venv
from pathlib import Path


def environment_python(environment: Path) -> Path:
    """Return the platform-specific Python executable inside an environment."""
    if sys.platform == "win32":
        return environment / "Scripts" / "python.exe"
    return environment / "bin" / "python"


def main() -> None:
    """Create a local environment, install requests, and show its packages."""
    parser = argparse.ArgumentParser(description="Verify a project virtual environment.")
    parser.add_argument("--venv", type=Path, default=Path(".venv"))
    args = parser.parse_args()

    # Keep generated dependencies inside the selected project environment.
    # Do not activate the environment in the parent process; invoke its Python directly.
    environment = args.venv.resolve()
    if not environment.exists():
        venv.EnvBuilder(with_pip=True).create(environment)

    python = environment_python(environment)
    if not python.is_file():
        raise FileNotFoundError(f"Virtual environment Python not found: {python}")

    subprocess.run(
        [str(python), "-m", "pip", "install", "requests"],
        check=True,
    )
    result = subprocess.run(
        [
            str(python),
            "-c",
            "import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    interpreter_path, is_isolated = result.stdout.strip().splitlines()
    if is_isolated != "True":
        raise RuntimeError(f"Interpreter is not isolated: {interpreter_path}")

    print(interpreter_path, flush=True)
    subprocess.run([str(python), "-m", "pip", "list"], check=True)


if __name__ == "__main__":
    main()
