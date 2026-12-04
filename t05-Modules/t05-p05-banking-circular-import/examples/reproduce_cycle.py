"""Run the intentionally broken circular-import example in a child process."""

import os
import subprocess
import sys
from pathlib import Path


def main() -> None:
    """Print the import error produced by the isolated broken package."""
    broken_package_path = Path(__file__).parent / "before"
    environment = os.environ.copy()
    existing_pythonpath = environment.get("PYTHONPATH")
    environment["PYTHONPATH"] = os.pathsep.join(
        path
        for path in (str(broken_package_path), existing_pythonpath)
        if path
    )

    result = subprocess.run(
        [sys.executable, "-c", "import bank.accounts"],
        capture_output=True,
        check=False,
        env=environment,
        text=True,
    )
    if result.returncode == 0:
        raise RuntimeError("The broken example unexpectedly imported successfully")
    print(result.stderr.strip())


if __name__ == "__main__":
    main()
