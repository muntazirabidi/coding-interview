"""
Rank candidates against a role spec. 35 minutes. Python, no AI.

A recruiter opens a role and wants a shortlist. Write rank(candidates, role, k) that
returns the top k as a list of (name, score) tuples.

Rules:
  1. Exclude a candidate if they miss any "must" skill, have fewer than min_years,
     or their location is not in role["locations"]. Skills match case-insensitively.
  2. score = 10 * (number of "nice" skills they have) + min(years, 10)
  3. If salary_ask > role["max_salary"], subtract 5. (Don't exclude them.)
  4. Ties: lower salary_ask first, then name A to Z.

Before you code: say your plan out loud in 2 or 3 sentences, and your Big O.
"""

ROLE = {
    "must": ["python", "sql"],
    "nice": ["aws", "react"],
    "min_years": 3,
    "locations": ["London", "Remote"],
    "max_salary": 120000,
}

CANDIDATES = [
    {"name": "Ana", "skills": ["Python", "SQL", "AWS"], "years": 5, "location": "London", "salary_ask": 110000},
    {"name": "Ben", "skills": ["python", "sql", "aws", "react"], "years": 2, "location": "London", "salary_ask": 90000},
    {"name": "Cy", "skills": ["python", "SQL", "react"], "years": 7, "location": "Remote", "salary_ask": 130000},
    {"name": "Dee", "skills": ["python", "sql"], "years": 12, "location": "London", "salary_ask": 100000},
    {"name": "Eli", "skills": ["python", "aws"], "years": 8, "location": "London", "salary_ask": 95000},
    {"name": "Fay", "skills": ["PYTHON", "sql", "aws"], "years": 5, "location": "London", "salary_ask": 100000},
    {"name": "Gus", "skills": ["python", "sql", "react"], "years": 3, "location": "Paris", "salary_ask": 80000},
    {"name": "Hal", "skills": ["python", "sql", "react"], "years": 5, "location": "Remote", "salary_ask": 110000},
]


def rank(candidates: list[dict], role: dict, k: int) -> list[tuple[str, int]]:
    raise NotImplementedError


# ---- tests: leave as they are ----
if __name__ == "__main__":
    checks = [
        ("top 3 with tie rules", rank(CANDIDATES, ROLE, 3) == [("Fay", 15), ("Ana", 15), ("Hal", 15)]),
        ("full list", rank(CANDIDATES, ROLE, 10) == [("Fay", 15), ("Ana", 15), ("Hal", 15), ("Cy", 12), ("Dee", 10)]),
        ("salary penalty applied", dict(rank(CANDIDATES, ROLE, 10)).get("Cy") == 12),
        ("excluded: years, skill, location", not {"Ben", "Eli", "Gus"} & {n for n, _ in rank(CANDIDATES, ROLE, 10)}),
        ("k larger than list is fine", len(rank(CANDIDATES, ROLE, 99)) == 5),
        ("empty input", rank([], ROLE, 3) == []),
    ]
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    print(f"{sum(ok for _, ok in checks)}/{len(checks)} passed")
