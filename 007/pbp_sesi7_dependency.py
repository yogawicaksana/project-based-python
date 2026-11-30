"""SESI 7 — Using a third-party dependency and requirements.txt.

Shows:
  - installing / importing a package that is not in the standard library
  - why calendar arithmetic needs one (timedelta vs relativedelta)
  - where the package lives (site-packages), and its transitive dependency
  - what requirements.txt must contain, and what pip freeze adds
  - the ModuleNotFoundError a clean clone hits

Run:  python pbp_sesi7_dependency.py
Needs: python-dateutil  (this machine has 2.8.2)
"""
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

print("=" * 62)
print("1. A THIRD-PARTY PACKAGE, AND WHERE IT LIVES")
print("=" * 62)
try:
    import dateutil
    from dateutil.relativedelta import relativedelta
except ModuleNotFoundError:
    print("dateutil is NOT installed in this interpreter.")
    print("Fix:  python -m pip install python-dateutil")
    sys.exit(1)

print("dateutil version :", dateutil.__version__)
print("installed at     :", dateutil.__file__)
print("-> it lives in site-packages, not in your project folder")
print("-> never commit it; put it in requirements.txt instead")

print()
print("=" * 62)
print("2. WHY THE STANDARD LIBRARY IS NOT ENOUGH")
print("=" * 62)
start = date(2026, 1, 31)
print("start                 :", start)
print("+ timedelta(days=30)  :", start + timedelta(days=30), " <- not 'one month'")
print("+ relativedelta(months=1):", start + relativedelta(months=1), " <- calendar arithmetic")


def next_review(last: date, months: int = 1) -> date:
    """Calendar-correct 'review in N months', using the dependency."""
    return last + relativedelta(months=months)


print("next_review(2026-11-20)   ->", next_review(date(2026, 11, 20)))
print("next_review(2026-11-20, 3)->", next_review(date(2026, 11, 20), 3))

print()
print("=" * 62)
print("3. THE TRANSITIVE DEPENDENCY")
print("=" * 62)
show = subprocess.run([sys.executable, "-m", "pip", "show", "python-dateutil"],
                      capture_output=True, text=True).stdout
for line in show.splitlines():
    if line.split(":")[0] in ("Name", "Version", "Requires"):
        print("  " + line)
try:
    import six
    print("  six installed   :", six.__version__, "(dateutil requires it, you never asked for it)")
except ModuleNotFoundError:
    print("  six: not importable")

print()
print("=" * 62)
print("4. requirements.txt: PIN WHAT YOU TESTED, FREEZE WHAT YOU GOT")
print("=" * 62)
handwritten = """python-dateutil==2.8.2
"""
frozen = "\n".join(
    line for line in subprocess.run([sys.executable, "-m", "pip", "freeze"],
                                    capture_output=True, text=True).stdout.splitlines()
    if line.lower().startswith(("python-dateutil", "six"))
)
print("hand-written requirements.txt:")
print(handwritten)
print("pip freeze (the fully resolved set):")
print(frozen)
print()
print("Both install dateutil 2.8.2. Only the second pins the transitive")
print("dependency, which is what makes another machine identical.")

print()
print("=" * 62)
print("5. THE MISTAKE: IMPORTING SOMETHING THAT IS NOT INSTALLED")
print("=" * 62)
try:
    import definitely_not_installed_pkg  # noqa: F401
except ModuleNotFoundError as exc:
    print("ModuleNotFoundError:", exc)
    print("-> the error names the MODULE, not the pip package.")
    print("   The fix is `python -m pip install ...`, not editing the code.")

print()
print("=" * 62)
print("6. CHECKLIST FOR THIS SESSION")
print("=" * 62)
root = Path(__file__).parent
req = root / "requirements.txt"
print("  requirements.txt in this folder?", "yes" if req.exists() else "no -> create it")
print("  contents should be the FROZEN set, e.g.:")
print("      python-dateutil==2.8.2")
print("      six==<the version you actually installed>")
print("  .gitignore should contain: .venv/  __pycache__/  *.pyc")
print("  README should say: python -m venv .venv -> activate -> pip install -r requirements.txt")
