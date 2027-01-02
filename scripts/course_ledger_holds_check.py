#!/usr/bin/env python3
"""Run aero1, fluids and thermo correction-ledger checks, respecting recorded holds.

AERO1-001n and THERMO-003h stay held with TOOLKIT-001. Any other ledger failure
is blocking.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOLDS = {
    "AERO1-001n": "Held with TOOLKIT-001",
    "THERMO-003h": "shared text held for TOOLKIT-001",
}
COMMANDS = [
    [sys.executable, str(ROOT / "scripts/courses/aero1_plus/checks.py")],
    [sys.executable, str(ROOT / "scripts/courses/fluids_plus/checks.py")],
    [sys.executable, str(ROOT / "scripts/courses/thermo_plus/checks.py")],
]


def hold_rows_present():
    problems = []
    aero = (ROOT / "scripts/courses/aero1_plus/ledger_rows.md").read_text(encoding="utf-8")
    thermo = (ROOT / "scripts/courses/thermo_plus/ledger_rows.md").read_text(encoding="utf-8")
    if "AERO1-001n" not in aero or "Held" not in aero:
        problems.append("AERO1-001n hold is missing from the Aerodynamics I ledger")
    if "THERMO-003h" not in thermo or "held" not in thermo.lower():
        problems.append("THERMO-003h hold is missing from the Thermodynamics ledger")
    return problems


def main():
    problems = hold_rows_present()
    for cmd in COMMANDS:
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        if proc.returncode != 0:
            problems.append(f"{' '.join(cmd[-1:])} failed")
    if problems:
        print("\n".join(problems))
        return 1
    print("course correction ledgers: 0 problems; holds AERO1-001n and THERMO-003h preserved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
