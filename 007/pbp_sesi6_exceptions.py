"""SESI 6 — Exception handling.

Shows:
  - reading a traceback bottom-up
  - try / except / else / finally, each in its place
  - catching a specific type, and the hierarchy that makes it work
  - a custom exception family for a project
  - `raise ... from` to keep the cause
  - why a bare `except:` is a defect

Run:  python pbp_sesi6_exceptions.py
"""
import json
from pathlib import Path

print("=" * 62)
print("1. THE FOUR CLAUSES")
print("=" * 62)


def parse_int(text: str) -> int:
    try:
        value = int(text)
    except ValueError as exc:                 # only the failure we can handle
        print(f"  except : could not parse {text!r} -> {exc}")
        raise
    else:                                     # ran only when try succeeded
        print(f"  else   : parsed {value}")
        return value
    finally:                                  # always runs
        print("  finally: done with this input")


for t in ("42", "abc"):
    print(f"input {t!r}")
    try:
        parse_int(t)
    except ValueError:
        print("  caller handled the re-raised error")

print()
print("=" * 62)
print("2. THE HIERARCHY: CATCH THE PARENT IF YOU MEAN IT")
print("=" * 62)
print("  FileNotFoundError -> OSError -> Exception")
print("  JSONDecodeError   -> ValueError -> Exception")
print("  issubclass(FileNotFoundError, OSError) ->", issubclass(FileNotFoundError, OSError))
print("  issubclass(json.JSONDecodeError, ValueError) ->", issubclass(json.JSONDecodeError, ValueError))

print()
print("=" * 62)
print("3. A PROJECT'S OWN EXCEPTION FAMILY")
print("=" * 62)


class StudyLogError(Exception):
    """Base class for every error this project raises."""


class StorageError(StudyLogError):
    """Reading or writing the data file failed."""


class ValidationError(StudyLogError):
    """The data itself is wrong."""


def load_sessions(path: Path) -> list:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []                                   # first run is not an error
    except OSError as exc:
        raise StorageError(f"cannot read {path}") from exc
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise StorageError(f"{path} is not valid JSON") from exc
    if not isinstance(data, list):
        raise ValidationError(f"{path} must contain a list, got {type(data).__name__}")
    for row in data:
        if "topic" not in row:
            raise ValidationError(f"row missing 'topic': {row!r}")
    return data


work = Path(__import__("tempfile").mkdtemp(prefix="sesi6_"))
print("missing file ->", load_sessions(work / "nope.json"))

bad_json = work / "bad.json"
bad_json.write_text("not json at all", encoding="utf-8")
try:
    load_sessions(bad_json)
except StorageError as exc:
    print("bad json     ->", type(exc).__name__ + ":", exc)
    print("   cause kept:", type(exc.__cause__).__name__)

wrong_shape = work / "wrong.json"
wrong_shape.write_text('{"topic": "algoritma"}', encoding="utf-8")
try:
    load_sessions(wrong_shape)
except ValidationError as exc:
    print("wrong shape  ->", type(exc).__name__ + ":", exc)

print()
print("=" * 62)
print("4. CATCHING THE BASE CLASS CATCHES EVERYTHING YOU RAISE")
print("=" * 62)
for path in (bad_json, wrong_shape):
    try:
        load_sessions(path)
    except StudyLogError as exc:
        print(f"  {path.name:12} -> caught as StudyLogError: {type(exc).__name__}")

print()
print("=" * 62)
print("5. WHY A BARE except: IS A DEFECT")
print("=" * 62)


def careless() -> str:
    try:
        return str(1 / 0)
    except:                       # noqa: E722  — catches EVERYTHING
        return "0"                # the bug is now invisible


def careful() -> str:
    try:
        return str(1 / 0)
    except ZeroDivisionError:
        return "0"


print("  careless() ->", careless(), " <- silent, and the caller cannot tell")
print("  careful()  ->", careful(), "  <- also returns 0, but only for this cause")
try:
    int("abc")
except (ValueError, TypeError) as exc:
    print("  named catches keep real bugs visible:", type(exc).__name__)
print()
print("  A bare except: also swallows KeyboardInterrupt, NameError and typos.")
print("  Catch the type you can actually handle; let the rest reach the surface.")
