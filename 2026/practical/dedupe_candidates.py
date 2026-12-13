"""
Parse and dedupe candidate records. 35 minutes. Python, no AI.

A recruiting product imports candidates from two sources: a careers-site form
and a CSV from a sourcing tool. The same person often appears more than once.

Input: RAW, a CSV string (below). Columns: source, name, email, phone, applied_at.
Data is messy: extra spaces, mixed-case emails, phone numbers in different formats,
blank fields, dates as ISO timestamps.

Write dedupe(raw: str) -> list[dict] that returns one record per person:
  1. Two rows are the same person if their emails match after trimming and
     lowercasing.
  2. Each output record has: name, email (normalised), phone (digits only, or None),
     first_applied_at (earliest applied_at as an ISO string), sources (sorted list,
     no repeats).
  3. For name and phone, keep the value from the most recent row that has one.
  4. Skip rows with no email, and return them separately via skipped(raw) -> int
     (the count).
  5. Output sorted by first_applied_at, oldest first.

Before you code: say your plan out loud in 2 or 3 sentences, and your Big O.
"""

import csv, io, re

RAW = """source,name,email,phone,applied_at
careers,Ana Silva, ana.silva@mail.com ,+44 7700 900123,2026-11-02T09:15:00
sourcer,ana silva,ANA.SILVA@mail.com,07700900123,2026-10-28T14:00:00
careers,Ben Okafor,ben@okafor.dev,,2026-11-05T11:30:00
sourcer,Chen Wei,,+1 (415) 555-0199,2026-11-01T08:00:00
sourcer,Benjamin Okafor,Ben@Okafor.dev,(020) 7946 0958,2026-11-06T16:45:00
careers,Dina Haddad,dina.h@mail.co,  ,2026-11-03T10:00:00
careers,Ana S.,ana.silva@mail.com,,2026-11-04T12:00:00
"""


def dedupe(raw: str) -> list[dict]:
    reader = csv.reader(io.StringIO(raw))
    next(reader)
    groups = {}
    for source, name, email, phone, applied_at in reader:
        email = email.strip().lower()
        if not email:
            continue
        groups.setdefault(email, []).append({
            "source": source,
            "name": name.strip(),
            "phone": re.sub(r'[^0-9]', '', phone),
            "applied_at": applied_at,
        })

    records = []
    for email, rows in groups.items():
        rows.sort(key=lambda x: x["applied_at"])
        name = None
        phone = None
        for r in rows:
            if r["name"]:
                name = r["name"]
            if r["phone"]:
                phone = r["phone"]
        records.append({
            "email": email,
            "name": name,
            "phone": phone,
            "first_applied_at": rows[0]["applied_at"],
            "sources": sorted({r["source"] for r in rows}),
        })
        records.sort(key=lambda x: x["first_applied_at"])
    return records

        
def skipped(raw: str) -> int:
    reader = csv.reader(io.StringIO(raw))
    next(reader)
    skipped_count = 0
    for row in reader:
        if not row[2]:
            skipped_count += 1
    return skipped_count



# ---- tests: leave as they are ----
if __name__ == "__main__":
    out = dedupe(RAW)
    emails = [r["email"] for r in out]
    checks = [
        ("three people", len(out) == 3),
        ("sorted oldest first", emails == ["ana.silva@mail.com", "dina.h@mail.co", "ben@okafor.dev"]),
        ("ana first applied", out[0]["first_applied_at"] == "2026-10-28T14:00:00"),
        ("ana sources", out[0]["sources"] == ["careers", "sourcer"]),
        ("ana name from latest row", out[0]["name"] == "Ana S."),
        ("ana phone from latest row that has one", out[0]["phone"] == "447700900123"),
        ("ben name and phone", out[2]["name"] == "Benjamin Okafor" and out[2]["phone"] == "02079460958"),
        ("dina blank phone is None", out[1]["phone"] is None),
        ("one skipped", skipped(RAW) == 1),
    ]
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    print(f"{sum(ok for _, ok in checks)}/{len(checks)} passed")
