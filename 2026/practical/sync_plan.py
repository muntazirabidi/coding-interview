"""
Plan an incremental sync from an ATS into our database. 35 minutes.

Each night we pull every candidate from the customer's ATS (Applicant Tracking System)
and update our copy. Write plan_sync(ours, theirs) that decides what to do,
without changing anything yet:

  ours:   dict of id -> record. Each record has stage, updated_at (ISO string), source
          ("ats" if it came from the ATS, "manual" if a recruiter added it in our app).
  theirs: list of records from the ATS, each with id, stage, updated_at.

Return {"create": [...], "update": [...], "delete": [...], "conflicts": [...]}, each a
sorted list of ids:
  1. create: in theirs, not in ours.
  2. update: in both, theirs.updated_at is newer than ours, and stage differs.
  3. conflicts: in both, stage differs, but ours is newer (someone edited it in our app).
     Don't overwrite those.
  4. delete: in ours with source "ats" but missing from theirs. Never delete "manual".

Before you code: say your plan out loud and your Big O.
"""


def plan_sync(ours: dict, theirs: list[dict]) -> dict:
    raise NotImplementedError


# ---- tests: leave as they are ----
if __name__ == "__main__":
    OURS = {
        "a1": {"stage": "screen", "updated_at": "2026-11-01T09:00:00", "source": "ats"},
        "a2": {"stage": "onsite", "updated_at": "2026-11-03T09:00:00", "source": "ats"},
        "a3": {"stage": "screen", "updated_at": "2026-11-02T09:00:00", "source": "ats"},
        "a4": {"stage": "offer", "updated_at": "2026-11-05T09:00:00", "source": "ats"},
        "m1": {"stage": "screen", "updated_at": "2026-11-01T09:00:00", "source": "manual"},
    }
    THEIRS = [
        {"id": "a1", "stage": "onsite", "updated_at": "2026-11-04T09:00:00"},
        {"id": "a2", "stage": "onsite", "updated_at": "2026-11-03T09:00:00"},
        {"id": "a3", "stage": "rejected", "updated_at": "2026-11-01T12:00:00"},
        {"id": "a5", "stage": "screen", "updated_at": "2026-11-06T09:00:00"},
    ]
    plan = plan_sync(OURS, THEIRS)
    checks = [
        ("create", plan["create"] == ["a5"]),
        ("update", plan["update"] == ["a1"]),
        ("conflict, ours is newer", plan["conflicts"] == ["a3"]),
        ("delete ats only, keep manual", plan["delete"] == ["a4"]),
        ("unchanged record does nothing", "a2" not in sum(plan.values(), [])),
        ("empty both", plan_sync({}, []) == {"create": [], "update": [], "delete": [], "conflicts": []}),
    ]
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    print(f"{sum(ok for _, ok in checks)}/{len(checks)} passed")
