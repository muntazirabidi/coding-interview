"""
CSV parser from scratch. 45 minutes. No csv module.

Write parse_csv(text) -> (rows, errors):
  - rows: list of dicts keyed by the header (first line).
  - errors: list of (line_number, message). line_number is 1-based, the line where
    that row starts.
Rules:
  1. Fields are separated by commas.
  2. A field may be wrapped in double quotes. Inside quotes, commas and newlines are
     part of the value, and "" means one literal " character.
  3. A row with the wrong number of fields is skipped and reported as an error.
  4. A quote that is never closed is reported as an error at the line where its row started.
  5. Skip empty lines.

Before you code: say your plan. Hint for the plan only: think about why
text.split("\n") then split(",") fails here.
"""


def parse_csv(text: str) -> tuple[list[dict], list[tuple[int, str]]]:
    raise NotImplementedError


# ---- tests: leave as they are ----
if __name__ == "__main__":
    TEXT = (
        'name,city,note\n'
        'Ana,London,"likes, commas"\n'
        '"Ben ""B"" Okafor",Leeds,plain\n'
        'Cy,Paris\n'
        'Dee,Berlin,"two\nlines"\n'
        '\n'
        'Eli,Rome,ok,extra\n'
    )
    rows, errors = parse_csv(TEXT)
    names = [r["name"] for r in rows]
    checks = [
        ("three good rows", names == ["Ana", 'Ben "B" Okafor', "Dee"]),
        ("comma inside quotes", rows[0]["note"] == "likes, commas" if rows else False),
        ("newline inside quotes", rows[2]["note"] == "two\nlines" if len(rows) > 2 else False),
        ("errors on the right lines", [ln for ln, _ in errors] == [4, 8]),
        ("unclosed quote", [ln for ln, _ in parse_csv('a,b\n1,"oops\n')[1]] == [2]),
        ("header only", parse_csv("a,b\n") == ([], [])),
    ]
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    print(f"{sum(ok for _, ok in checks)}/{len(checks)} passed")
