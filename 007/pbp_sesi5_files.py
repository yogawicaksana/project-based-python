"""SESI 5 — File handling: text, JSON, CSV, and the traps.

Shows:
  - modes: "w" truncates, "a" appends, "r" reads
  - always pass encoding="utf-8"
  - the file cursor: reading twice returns ''
  - JSON save/restore, and what a corrupt file does
  - the CSV newline trap on Windows (measured in bytes)

Run:  python pbp_sesi5_files.py
"""
import csv
import json
import tempfile
from pathlib import Path

work = Path(tempfile.mkdtemp(prefix="sesi5_"))
print("working directory:", work)
print()

print("=" * 62)
print("1. MODE 'w' TRUNCATES")
print("=" * 62)
log = work / "notes.txt"
log.write_text("old content\n", encoding="utf-8")
print("before      :", repr(log.read_text(encoding="utf-8")))
with open(log, "w", encoding="utf-8") as f:
    f.write("new\n")
print("after 'w'   :", repr(log.read_text(encoding="utf-8")), " <- old content is gone")

with open(log, "a", encoding="utf-8") as f:
    f.write("appended\n")
print("after 'a'   :", repr(log.read_text(encoding="utf-8")))

print()
print("=" * 62)
print("2. THE CURSOR: READING TWICE")
print("=" * 62)
with open(log, encoding="utf-8") as f:
    first = f.read()
    second = f.read()
print("first  read ->", repr(first))
print("second read ->", repr(second), " <- cursor is already at the end")

with open(log, encoding="utf-8") as f:
    line1 = f.readline()
    rest = f.read()
print("readline    ->", repr(line1), "| then read ->", repr(rest))

print()
print("=" * 62)
print("3. JSON: SAVE AND RESTORE")
print("=" * 62)
sessions = [
    {"topic": "algoritma", "minutes": 90},
    {"topic": "basis data", "minutes": 60},
]
data_file = work / "sessions.json"
data_file.write_text(json.dumps(sessions, indent=2, ensure_ascii=False), encoding="utf-8")
print("written file:")
print(data_file.read_text(encoding="utf-8"))

loaded = json.loads(data_file.read_text(encoding="utf-8"))
print("restored ->", loaded)
print("same?    ->", loaded == sessions)

print()
print("=" * 62)
print("4. A CORRUPT FILE RAISES json.JSONDecodeError")
print("=" * 62)
bad = work / "corrupt.json"
bad.write_text('{"topic": ', encoding="utf-8")
try:
    json.loads(bad.read_text(encoding="utf-8"))
except json.JSONDecodeError as exc:
    print("JSONDecodeError:", exc)
    print("is it a ValueError? ->", isinstance(exc, ValueError),
          " (so except ValueError catches it too)")

print()
print("=" * 62)
print("5. CSV AND THE WINDOWS NEWLINE TRAP (measured)")
print("=" * 62)
for kwargs, name in [({}, "without newline=''"), ({"newline": ""}, "with newline=''")]:
    p = work / f"rows_{'a' if kwargs else 'b'}.csv"
    with open(p, "w", encoding="utf-8", **kwargs) as f:
        csv.writer(f).writerow(["a", "b"])
    print(f"  {name:20} bytes ->", p.read_bytes())

print("  '\\r\\r\\n' means Python added a \\r on top of the writer's own")
print("  -> always open CSV files with newline=''")

print()
print("=" * 62)
print("6. SAVE WITHOUT DESTROYING: WRITE A TEMP FILE, THEN REPLACE")
print("=" * 62)


def save_safely(path: Path, rows: list) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    tmp.replace(path)


save_safely(data_file, sessions + [{"topic": "jaringan", "minutes": 30}])
print("after safe save ->", json.loads(data_file.read_text(encoding="utf-8")))
print("leftover .tmp files ->", [p.name for p in work.glob("*.tmp")] or "none")
