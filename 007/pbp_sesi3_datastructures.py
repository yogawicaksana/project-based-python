"""SESI 3 — Lists, tuples, dicts and sets.

Every block below prints the real behaviour, including the four mistakes
that cost marks in the midterm.

Run:  python pbp_sesi3_datastructures.py
"""
print("=" * 62)
print("1. APPEND vs EXTEND")
print("=" * 62)
a = ["algoritma"]
a.append(["basis data", "jaringan"])     # adds ONE object (a list)
print("append ->", a)

b = ["algoritma"]
b.extend(["basis data", "jaringan"])     # adds each element
print("extend ->", b)

print()
print("=" * 62)
print("2. SORT RETURNS None  (the classic)")
print("=" * 62)
topics = ["c", "a", "b"]
result = topics.sort()
print("result = topics.sort() ->", result)
print("topics                 ->", topics, "  <- sorted in place")
print("correct form           -> sorted(topics) =", sorted(topics), "(a NEW list)")

print()
print("=" * 62)
print("3. ALIASING vs COPY")
print("=" * 62)
x = ["algoritma"]
y = x                      # second name for the same object
y.append("basis data")
print("y = x; y.append(...)  -> x =", x, "| x is y:", x is y)

p = ["algoritma"]
q = p.copy()               # a new list
q.append("basis data")
print("q = p.copy(); q.append-> p =", p, "| p is q:", p is q)

# shallow copy of nested rows still shares the inner lists
rows = [["a", 1]]
shallow = rows.copy()
shallow[0][1] = 999
print("shallow copy of nested rows -> rows =", rows, " <- inner list is shared")

print()
print("=" * 62)
print("4. REMOVING WHILE ITERATING  (skip bug)")
print("=" * 62)
topics = ["algoritma", "algoritma", "basis data", "jaringan"]
for t in topics:
    if t == "algoritma":
        topics.remove(t)
print("for-loop remove ->", topics, "  <- one 'algoritma' survived")

safe = ["algoritma", "algoritma", "basis data", "jaringan"]
kept = [t for t in safe if t != "algoritma"]
print("comprehension   ->", kept)

print()
print("=" * 62)
print("5. DICT: COUNTING AND GROUPING")
print("=" * 62)
sessions = [
    {"topic": "algoritma", "minutes": 90},
    {"topic": "basis data", "minutes": 120},
    {"topic": "algoritma", "minutes": 60},
    {"topic": "jaringan", "minutes": 30},
]

totals = {}
for s in sessions:
    totals[s["topic"]] = totals.get(s["topic"], 0) + s["minutes"]
print("totals          ->", totals)
print("busiest topic   ->", max(totals, key=totals.get), "(key, not value)")

grouped = {}
for s in sessions:
    grouped.setdefault(s["topic"], []).append(s["minutes"])
print("grouped         ->", grouped)

print()
print("=" * 62)
print("6. DICT: get() vs []")
print("=" * 62)
d = {"topic": "algoritma"}
print('d.get("minutes", 0) ->', d.get("minutes", 0), "  <- default, no crash")
try:
    d["minutes"]
except KeyError as exc:
    print('d["minutes"]        -> KeyError:', exc)

print()
print("=" * 62)
print("7. SET: MEMBERSHIP AND DEDUPLICATION")
print("=" * 62)
words = ["cat", "dog", "cat", "bird", "dog"]
print("list  ->", words)
print("set   ->", set(words), "(duplicates gone, order not guaranteed)")
print("count of unique ->", len(set(words)), "of", len(words))
