"""Run the finite replays for the seven sporadic interpolation drafts."""

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1] / "conjectures"
TOPICS = (
    "almkvist-eta",
    "apery-zeta-two",
    "cooper-s7",
    "cooper-s18",
    "fourth-powers",
    "zagier-b",
    "zagier-f",
)


def main():
    import sympy

    print("SymPy", sympy.__version__, flush=True)
    for topic in TOPICS:
        for name in ("verify.py", "check_reduction.py"):
            path = ROOT / topic / name
            if name == "check_reduction.py" and topic in (
                "cooper-s7",
                "zagier-b",
                "zagier-f",
            ):
                continue
            print(f"\n{topic}/{name}", flush=True)
            subprocess.run(
                [sys.executable, "-B", str(path)], check=True, cwd=path.parent
            )
    print("All finite checks passed. Analytic arguments require review.")


if __name__ == "__main__":
    main()
