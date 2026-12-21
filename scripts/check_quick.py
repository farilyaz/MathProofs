"""Run the standard-library contributor checks from any working directory."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS = (
    "scripts/check_docs.py",
    "conjectures/searles-counterexample/verify.py",
    "conjectures/balanced-binary-arrays/verify_small_arrays.py",
)


def main():
    for name in CHECKS:
        path = ROOT / name
        print(f"\nChecking {name}", flush=True)
        subprocess.run([sys.executable, "-B", path.name], cwd=path.parent, check=True)
    print("\nAll quick checks passed.")


if __name__ == "__main__":
    main()
