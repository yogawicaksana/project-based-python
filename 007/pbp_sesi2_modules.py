"""SESI 2 — Functions, modules and packages.

What this shows, in one runnable file:
  - a function is a CONTRACT: name, parameters, return value, errors
  - a module is a file you import; a package is a folder with __init__.py
  - the difference between `import pkg.mod` and `from pkg import mod`

The file builds a real package on disk, imports it, and uses it — so the
mechanism is visible rather than described.

Run:  python pbp_sesi2_modules.py
"""
import sys
import tempfile
from pathlib import Path

print("=" * 62)
print("1. A FUNCTION IS A CONTRACT")
print("=" * 62)


def total_minutes(sessions: list[dict], topic: str | None = None) -> int:
    """Return the sum of minutes, optionally only for one topic.

    Parameters
    ----------
    sessions : list of {"topic": str, "minutes": int}
    topic    : if given, only sessions with this topic are counted

    Returns
    -------
    int  (0 for an empty list — never None)

    Raises
    ------
    ValueError  if any session is missing "minutes" or minutes is negative
    """
    if not isinstance(sessions, list):
        raise TypeError("sessions must be a list")
    total = 0
    for s in sessions:
        if "minutes" not in s:
            raise ValueError(f"session {s!r} has no 'minutes'")
        if s["minutes"] < 0:
            raise ValueError("minutes must not be negative")
        if topic is None or s.get("topic") == topic:
            total += s["minutes"]
    return total


data = [{"topic": "algoritma", "minutes": 90}, {"topic": "basis data", "minutes": 60}]
print("total_minutes(data)              ->", total_minutes(data))
print('total_minutes(data, "algoritma") ->', total_minutes(data, "algoritma"))
print("total_minutes([])                ->", total_minutes([]), "  <- empty is 0, not None")
try:
    total_minutes(data, "kosong")
    total_minutes([{"topic": "x"}])
except ValueError as exc:
    print("invalid input                    -> ValueError:", exc)

print()
print("=" * 62)
print("2. BUILD A REAL PACKAGE ON DISK, THEN IMPORT IT")
print("=" * 62)
root = Path(tempfile.mkdtemp())
pkg = root / "studylog"
pkg.mkdir()

(pkg / "__init__.py").write_text(
    '"""StudyLog package: the public API is declared here."""\n'
    "from .sessions import add_session, total_minutes as total  # noqa: F401\n"
    '__all__ = ["add_session", "total"]\n',
    encoding="utf-8",
)
(pkg / "sessions.py").write_text(
    "def add_session(store, topic, minutes):\n"
    "    store.append({'topic': topic, 'minutes': minutes})\n"
    "    return store\n"
    "\n"
    "def total_minutes(store):\n"
    "    return sum(s['minutes'] for s in store)\n",
    encoding="utf-8",
)

print("created:")
for p in sorted(pkg.iterdir()):
    print("   ", p.relative_to(root))

sys.path.insert(0, str(root))

print()
print("=" * 62)
print("3. THREE DIFFERENT WAYS TO IMPORT")
print("=" * 62)
import studylog                          # binds the package
from studylog import sessions            # binds the MODULE object
from studylog.sessions import add_session  # binds the FUNCTION

print("import studylog                  ->", type(studylog).__name__)
print("from studylog import sessions    ->", type(sessions).__name__, "(a module, not the functions)")
print("from studylog.sessions import ...->", add_session.__name__, "(the function itself)")

store = []
add_session(store, "algoritma", 90)
add_session(store, "basis data", 60)
print()
print("store                 ->", store)
print("sessions.total_minutes->", sessions.total_minutes(store), "(called through the module)")
print("studylog.total(...)   ->", studylog.total(store), "(re-exported by __init__.py)")

print()
print("=" * 62)
print("4. WHY __init__.py MATTERS")
print("=" * 62)
print("  It marks the folder as a package, runs when the package is imported,")
print("  and is the place where the PUBLIC API is declared (the re-export above).")
print("  Without it, `from studylog import total` would not exist and callers")
print("  would have to know the internal file layout.")


