"""
Pattern 1: hash maps and counting. Say the Big O out loud for each.

1. two_sum(nums, target): return the indexes [i, j] (i < j) of the two numbers that add up
   to target. Exactly one answer exists. Aim for one pass with a dict.
2. group_anagrams(words): group words that are anagrams of each other. Return a list of
   groups; each group sorted, and the groups sorted by their first word.
3. top_k_frequent(nums, k): the k most frequent numbers, most frequent first
   (ties: smaller number first).
"""


def two_sum(nums, target):
    ...


def group_anagrams(words):
    ...


def top_k_frequent(nums, k):
    ...


if __name__ == "__main__":
    tests = [
        ("two_sum basic", lambda: two_sum([2, 7, 11, 15], 9) == [0, 1]),
        ("two_sum later pair", lambda: two_sum([3, 2, 4], 6) == [1, 2]),
        ("two_sum same value", lambda: two_sum([3, 3], 6) == [0, 1]),
        ("anagrams", lambda: group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
            == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]),
        ("anagrams empty", lambda: group_anagrams([]) == []),
        ("top k", lambda: top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]),
        ("top k ties", lambda: top_k_frequent([4, 4, 5, 5, 6], 2) == [4, 5]),
    ]
    for name, t in tests:
        try:
            ok = t()
        except Exception as e:
            ok = False
        print(("PASS " if ok else "FAIL ") + name)
