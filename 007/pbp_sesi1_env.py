"""SESI 1 — Environment and virtual environments.

What this shows:
  - which interpreter is running, and whether a virtual environment is active
  - what sys.path is, and why "works on my machine" happens
  - the files a clean project needs

Run:  python pbp_sesi1_env.py
"""
import os
import sys
from pathlib import Path

print("=" * 62)
print("1. WHICH PYTHON IS RUNNING?")
print("=" * 62)
print("sys.executable :", sys.executable)
print("sys.version    :", sys.version.split()[0])
print("sys.prefix     :", sys.prefix)

# A virtual environment is active when sys.prefix differs from the base install.
in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
print("in a venv?     :", in_venv)
print("  -> the NAME 'python' resolves to sys.executable; activation only changed PATH")

print()
print("=" * 62)
print("2. WHERE PYTHON LOOKS FOR MODULES (sys.path)")
print("=" * 62)
for i, entry in enumerate(sys.path[:4], 1):
    print(f"  {i}. {entry or '(current directory)'}")
print("  -> site-packages is one of these; that is where pip installs")

print()
print("=" * 62)
print("3. THE PROJECT FILES A CLEAN CLONE NEEDS")
print("=" * 62)
checks = {
    "requirements.txt": "declares third-party dependencies",
    ".gitignore": "keeps .venv/ and __pycache__/ out of git",
    "README.md": "tells a teammate how to run it",
    "studylog/": "the package itself",
    "tests/": "something that proves a change did not break behaviour",
}
here = Path(__file__).parent
for name, why in checks.items():
    exists = (here / name).exists()
    print(f"  [{'x' if exists else ' '}] {name:18} {why}")

print()
print("=" * 62)
print("4. WHY 'IT WORKS ON MY MACHINE' HAPPENS")
print("=" * 62)
print("  Two machines, same code, different results when:")
print("   * a package was pip-installed globally here and not there")
print("   * a different interpreter runs the file (compare sys.executable)")
print("   * .venv exists but was never activated")
print()
print("  Fix: python -m venv .venv, activate it, then")
print("       python -m pip install -r requirements.txt")
print()
print("  Note: `python -m pip` installs into THIS interpreter.")
print("        Bare `pip` may belong to a different one.")
