"""Orchestrate SymPy, Lean 4, and optional MATLAB checks for Varignon's theorem."""

from pathlib import Path
import shutil
import subprocess
import sys
from typing import Optional, Sequence

ROOT = Path(__file__).resolve().parent


def run_tool(name: str, command: Sequence[str], *, timeout: int = 120) -> Optional[bool]:
    """Run an external tool; return None if its executable is unavailable."""
    if shutil.which(command[0]) is None:
        print(f"{name}: executable not found; skipped")
        return None

    try:
        result = subprocess.run(
            list(command),
            cwd=ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        print(f"{name}: timed out after {timeout} seconds")
        return False
    except OSError as exc:
        print(f"{name}: could not be started: {exc}")
        return False

    if result.stdout:
        print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")

    success = result.returncode == 0
    print(f"{name}: {'PASS' if success else 'FAIL'}")
    return success


def main() -> int:
    # Stage 1: run the standalone Python/SymPy symbolic verification.
    sympy_ok = run_tool(
        "SymPy",
        [sys.executable, str(ROOT / "varignon_check.py")],
    )
    if sympy_ok is not True:
        print("Pipeline stopped: the SymPy check did not pass.")
        return 1

    # Stage 2: formally check the Lean proof in a Mathlib-enabled Lake project.
    lean_ok = run_tool(
        "Lean 4",
        ["lake", "env", "lean", "Varignon.lean"],
    )
    if lean_ok is not True:
        print("Pipeline stopped: Lean verification is required but did not pass.")
        return 1

    # Stage 3: MATLAB is optional; if installed, its check must pass.
    matlab_file = ROOT / "varignon_check.m"
    if shutil.which("matlab") is not None:
        matlab_path = str(matlab_file).replace("'", "''")
        matlab_ok = run_tool(
            "MATLAB",
            ["matlab", "-batch", f"run('{matlab_path}')"],
        )
        if matlab_ok is not True:
            print("Pipeline stopped: the MATLAB check did not pass.")
            return 1
    else:
        print("MATLAB: executable not found; optional check skipped")

    print("Verification pipeline completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
