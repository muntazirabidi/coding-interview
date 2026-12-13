"""
Concept 1: group by key. 5 minutes. You write it.

ORDERS is a list of (customer, item) pairs. Write by_customer(orders) that returns
a dict: customer -> list of their items, in the order they appear.

Do it twice:
  a) with setdefault
  b) with defaultdict(list)  (then wrap it in dict(...) before returning)
"""
from collections import defaultdict

ORDERS = [("ana", "book"), ("ben", "pen"), ("ana", "lamp"), ("cy", "mug"), ("ben", "ink")]


def by_customer_a(orders):
    groups = {}
    for customer, item in orders:
        groups.setdefault(customer, []).append(item)
    return groups
    
def by_customer_b(orders):
    groups = defaultdict(list)
    for customer, item in orders:
        groups[customer].append(item)
    return dict(groups)



if __name__ == "__main__":
    want = {"ana": ["book", "lamp"], "ben": ["pen", "ink"], "cy": ["mug"]}
    print("a:", "PASS" if by_customer_a(ORDERS) == want else "FAIL")
    print("b:", "PASS" if by_customer_b(ORDERS) == want else "FAIL")
