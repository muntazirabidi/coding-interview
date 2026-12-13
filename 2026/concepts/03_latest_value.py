"""
Concept 3: latest non-empty value. 5 minutes. You write it.

UPDATES are profile edits for one person, in random order. Some fields are blank ("").
Write latest_profile(updates) that returns {"title": ..., "city": ...} using, for each
field, the value from the most recent update where that field is not blank.
If a field is never filled in, use None.

Steps: sort by "at" (oldest first), then loop and overwrite when the value is not blank.
"""

UPDATES = [
    {"at": "2026-11-05T10:00:00", "title": "", "city": "Leeds"},
    {"at": "2026-11-01T09:00:00", "title": "Engineer", "city": "London"},
    {"at": "2026-11-09T12:00:00", "title": "Senior Engineer", "city": ""},
    {"at": "2026-11-07T08:00:00", "title": "", "city": ""},
]


def latest_profile(updates=UPDATES):
    ...


if __name__ == "__main__":
    print("main:", "PASS" if latest_profile() == {"title": "Senior Engineer", "city": "Leeds"} else "FAIL")
    print("never filled:", "PASS" if latest_profile([{"at": "x", "title": "", "city": ""}]) == {"title": None, "city": None} else "FAIL")
    print("empty list:", "PASS" if latest_profile([]) == {"title": None, "city": None} else "FAIL")
