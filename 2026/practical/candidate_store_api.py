"""
An in-memory candidate store with filtering, sorting and pagination. 35 minutes.

A small backend for the candidate list page. Implement CandidateStore:
  - add(candidate): candidate is a dict with id, stage, score, created_at (an int).
  - list(stage=None, min_score=None, sort="created_at", limit=2, cursor=None)
      returns {"items": [ids], "next_cursor": str or None}
      * stage: only that stage. min_score: score >= min_score.
      * sort: "created_at" (oldest first) or "-score" (highest first). Ties by id A to Z.
      * Pass next_cursor back in to get the next page. None means no more pages.

Before you code: say your plan, the data shape, and the cost of one list() call.
"""


class CandidateStore:
    def add(self, candidate: dict) -> None:
        raise NotImplementedError

    def list(self, stage=None, min_score=None, sort="created_at", limit=2, cursor=None) -> dict:
        raise NotImplementedError


# ---- tests: leave as they are ----
if __name__ == "__main__":
    s = CandidateStore()
    for c in [
        {"id": "c1", "stage": "screen", "score": 3, "created_at": 1},
        {"id": "c2", "stage": "onsite", "score": 5, "created_at": 2},
        {"id": "c3", "stage": "onsite", "score": 4, "created_at": 3},
        {"id": "c4", "stage": "screen", "score": 5, "created_at": 4},
        {"id": "c5", "stage": "offer", "score": 2, "created_at": 5},
    ]:
        s.add(c)

    p1 = s.list()
    p2 = s.list(cursor=p1["next_cursor"]) if p1["next_cursor"] else {"items": [], "next_cursor": None}
    p3 = s.list(cursor=p2["next_cursor"]) if p2["next_cursor"] else {"items": [], "next_cursor": None}

    def all_pages(**kw):
        out, cur = [], None
        for _ in range(20):
            page = s.list(cursor=cur, **kw)
            out += page["items"]
            cur = page["next_cursor"]
            if cur is None:
                break
        return out

    checks = [
        ("page 1", p1["items"] == ["c1", "c2"] and p1["next_cursor"] is not None),
        ("page 2", p2["items"] == ["c3", "c4"]),
        ("page 3 is last", p3["items"] == ["c5"] and p3["next_cursor"] is None),
        ("filter by stage", s.list(stage="onsite")["items"] == ["c2", "c3"] and s.list(stage="onsite")["next_cursor"] is None),
        ("sort by score, ties by id", s.list(sort="-score", limit=10)["items"] == ["c2", "c4", "c3", "c1", "c5"]),
        ("min_score with sort", s.list(min_score=4, sort="-score", limit=10)["items"] == ["c2", "c4", "c3"]),
        ("paging with sort covers everything once", all_pages(sort="-score") == ["c2", "c4", "c3", "c1", "c5"]),
        ("no match", s.list(stage="hired") == {"items": [], "next_cursor": None}),
    ]
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    print(f"{sum(ok for _, ok in checks)}/{len(checks)} passed")
