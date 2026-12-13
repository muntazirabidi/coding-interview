"""
Concept 2: sets and comprehensions. 5 minutes. You write each one as a single line.
"""

TAGS = ["python", "SQL", "python", "aws", "sql", "react"]
PRICES = {"book": 12, "pen": 2, "lamp": 30, "mug": 8}


# a) A list of the tags in lowercase (keep repeats, keep order).
def a(tags = TAGS):
    return [tag.lower() for tag in tags]
    

# b) The unique tags in lowercase, as a set.
def b(tags= TAGS): 
    return set([tag.lower() for tag in tags])

# c) The unique lowercase tags as a sorted list.
def c(tags= TAGS): 
    return sorted(set([tag.lower() for tag in tags]))

# d) A dict of item -> price for items that cost 10 or more.
def d(prices=PRICES):
    return {item: price for item, price in prices.items() if price >= 10} 

# e) The total price of all items (sum over a generator, no list needed)
def e(prices=PRICES):
    return sum(price for price in prices.values())


if __name__ == "__main__":
    tests = [
        (a, ["python", "sql", "python", "aws", "sql", "react"]),
        (b, {"python", "sql", "aws", "react"}),
        (c, ["aws", "python", "react", "sql"]),
        (d, {"book": 12, "lamp": 30}),
        (e, 52),
    ]
    for fn, want in tests:
        try:
            ok = fn() == want
        except Exception as ex:
            ok = False
        print(fn.__name__, "PASS" if ok else "FAIL")
