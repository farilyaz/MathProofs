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
        checks = ["verify.py"]
        if topic in ("almkvist-eta", "apery-zeta-two", "cooper-s18", "fourth-powers"):
            checks.append("check_reduction.py")
        if topic == "almkvist-eta":
            checks.extend(["check_five.py", "check_exception.py"])
        for name in checks:
            path = ROOT / topic / name
            print(f"\n{topic}/{name}", flush=True)
            subprocess.run(
                [sys.executable, "-B", str(path)], check=True, cwd=path.parent
            )
    print("All finite checks passed. Analytic arguments require review.")


if __name__ == "__main__":
    main()
