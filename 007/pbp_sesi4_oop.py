"""SESI 4 — Classes and objects.

Shows:
  - a class, __init__, methods
  - the mutable CLASS-ATTRIBUTE trap (shared list) and its fix
  - __str__ vs __repr__
  - dataclass equality vs identity
  - composition: an object that holds another object

Run:  python pbp_sesi4_oop.py
"""
print("=" * 62)
print("1. A CLASS: DATA + BEHAVIOUR")
print("=" * 62)


class Session:
    def __init__(self, topic: str, minutes: int):
        self.topic = topic
        self.minutes = minutes

    def is_long(self, limit: int = 60) -> bool:
        return self.minutes > limit

    def __str__(self) -> str:
        return f"{self.topic} ({self.minutes} min)"

    def __repr__(self) -> str:
        return f"Session(topic={self.topic!r}, minutes={self.minutes})"

sesi = Session(
    topic="this is topic",
    minutes="180"
)

sesi.is_long()

s1 = Session("algoritma", 90)
print("str(s1)  ->", str(s1), "   <- for humans (print)")
print("repr(s1) ->", repr(s1), " <- for developers (debugger)")
print("s1.is_long() ->", s1.is_long(), "| s1.is_long(120) ->", s1.is_long(120))

print()
print("=" * 62)
print("2. THE CLASS-ATTRIBUTE TRAP")
print("=" * 62)


class Broken:
    tags = []                      # ONE list, created once, on the class

    def __init__(self, topic):
        self.topic = topic

    def add_tag(self, tag):
        self.tags.append(tag)


a, b = Broken("algoritma"), Broken("basis data")
a.add_tag("review")
print("a.tags ->", a.tags)
print("b.tags ->", b.tags, "  <- b never added a tag")
print("a.tags is b.tags ->", a.tags is b.tags)


class Fixed:
    def __init__(self, topic):
        self.topic = topic
        self.tags = []             # a NEW list for every object

    def add_tag(self, tag):
        self.tags.append(tag)


c, d = Fixed("algoritma"), Fixed("basis data")
c.add_tag("review")
print("fixed a.tags ->", c.tags, "| fixed b.tags ->", d.tags, "| same object ->", c.tags is d.tags)

print()
print("=" * 62)
print("3. EQUALITY vs IDENTITY")
print("=" * 62)
from dataclasses import dataclass


@dataclass
class Record:
    topic: str
    minutes: int


x = Record("algoritma", 90)
y = Record("algoritma", 90)
z = x
print("x == y ->", x == y, " (same VALUES, dataclass generated __eq__)")
print("x is y ->", x is y, " (different OBJECTS)")
print("x is z ->", x is z, " (same object)")

print()
print("=" * 62)
print("4. COMPOSITION: AN OBJECT THAT HOLDS AN OBJECT")
print("=" * 62)


class Storage:
    def __init__(self):
        self.rows = []

    def save(self, session: Session):
        self.rows.append(session)

    def all(self):
        return list(self.rows)


class StudyLog:
    """HAS-A storage. It is not a kind of storage, so it does not inherit."""

    def __init__(self, storage: Storage):
        self.storage = storage

    def add(self, topic: str, minutes: int):
        self.storage.save(Session(topic, minutes))

    def total(self) -> int:
        return sum(s.minutes for s in self.storage.all())


log = StudyLog(Storage())
log.add("algoritma", 90)
log.add("basis data", 60)
print("total minutes ->", log.total())
print("rows          ->", log.storage.all())
print("testable in isolation: swap in a fake Storage, no file system needed")
