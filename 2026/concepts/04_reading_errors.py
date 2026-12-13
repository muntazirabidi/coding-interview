"""
Concept 4: reading errors. 10 minutes.

Each function below has one bug. Run the file: it stops at the first error.
For each one:
  1. Read the LAST line of the error first: the error type and message.
  2. Then read the line number just above it.
  3. Say out loud what the error means, then fix it.
Run again until all five print PASS. Don't change the tests.
"""

def one():
    names = ["ana", "ben"]
    return [n.upper() for n in name]          # bug 1


def two():
    scores = {"ana": 4}
    return scores["ben"]                       # bug 2: missing keys should give 0


def three():
    total = "10"
    return total + 5                           # bug 3: should return 15


def four():
    word = "hello"
    return word.uppercase()                    # bug 4: should return "HELLO"


def five():
    items = [3, 1, 2]
    return items.sort()                        # bug 5: should return [1, 2, 3]


if __name__ == "__main__":
    for fn, want in [(one, ["ANA", "BEN"]), (two, 0), (three, 15), (four, "HELLO"), (five, [1, 2, 3])]:
        got = fn()
        print(fn.__name__, "PASS" if got == want else f"FAIL (got {got!r})")
