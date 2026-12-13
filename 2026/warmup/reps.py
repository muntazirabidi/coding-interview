"""
Toolkit reps: the small Python moves that make up most practical coding rounds.
10 minutes every morning before the drill. Delete your answers and redo them each day
until every one is automatic (under 1 minute each, no looking anything up).
Run: python3 reps.py
"""
from collections import Counter, defaultdict
from datetime import datetime

ROWS = [
    {"name": " Ana ", "team": "eng", "score": "4", "at": "2026-11-02T09:15:00"},
    {"name": "Ben", "team": "sales", "score": "", "at": "2026-11-01T08:00:00"},
    {"name": "Cy", "team": "eng", "score": "5", "at": "2026-11-03T10:00:00"},
]
CSV_TEXT = "name,team\nAna,eng\nBen,sales\n"

# 1. Parse CSV_TEXT into a list of dicts (use the csv module and io.StringIO).
def r1(): ...
# 2. Names, trimmed.
def r2(): ...
# 3. Scores as ints, skipping blanks.
def r3(): ...
# 4. Group names by team: {"eng": [...], "sales": [...]} (defaultdict).
def r4(): ...
# 5. Count rows per team (Counter).
def r5(): ...
# 6. Rows sorted by "at", newest first (parse with datetime.fromisoformat).
def r6(): ...
# 7. Sort by team ascending, then score descending (blank score counts as 0). Key is a tuple.
def r7(): ...
# 8. The row with the highest score (max with a key).
def r8(): ...
# 9. Average score per team, ignoring blanks, rounded to 1 decimal. Leave out teams with no scores.
def r9(): ...
# 10. A @dataclass Candidate(name: str, team: str, score: int | None) and a list of them from ROWS.
def r10(): ...
# 11. A function safe_int(s) that returns None instead of raising on "" or "abc" (try/except).
def r11(): ...
# 12. Page 2 (pages start at 1) of size 2 from [1, 2, 3, 4, 5] (slicing).
def r12(): ...

if __name__ == "__main__":
    tests = [
        (r1, [{"name": "Ana", "team": "eng"}, {"name": "Ben", "team": "sales"}]),
        (r2, ["Ana", "Ben", "Cy"]),
        (r3, [4, 5]),
        (lambda: dict(r4()), {"eng": [" Ana ", "Cy"], "sales": ["Ben"]}),
        (lambda: dict(r5()), {"eng": 2, "sales": 1}),
        (lambda: [r["name"] for r in r6()], ["Cy", " Ana ", "Ben"]),
        (lambda: [r["name"] for r in r7()], ["Cy", " Ana ", "Ben"]),
        (lambda: r8()["name"], "Cy"),
        (r9, {"eng": 4.5}),
        (lambda: [c.score for c in r10()], [4, None, 5]),
        (lambda: (r11("7"), r11(""), r11("abc")), (7, None, None)),
        (r12, [3, 4]),
    ]
    passed = 0
    for i, (fn, want) in enumerate(tests, 1):
        try:
            ok = fn() == want
        except Exception as e:
            ok = False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} r{i}")
    print(f"{passed}/{len(tests)}")
