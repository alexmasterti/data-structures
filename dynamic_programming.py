
"""
dynamic_programming.py
Classic DP patterns with short guidance.
Use DP when subproblems repeat and optimal structure composes.
"""

from typing import List

def coin_change_min(coins: List[int], amount: int) -> int:
    """
    Min coins to make amount. Returns -1 when impossible.
    Bottom up. Use for classic unbounded knapsack type problems.
    Time O(amount * len(coins)).
    """
    INF = amount + 1
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return -1 if dp[amount] == INF else dp[amount]

def lis_length(nums: List[int]) -> int:
    """
    Longest Increasing Subsequence length in O(n log n).
    Use when you need sequence structure with order.
    """
    import bisect
    tails: List[int] = []
    for x in nums:
        i = bisect.bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)

def edit_distance(a: str, b: str) -> int:
    """
    Levenshtein distance. Use when you compare strings with insert, delete, replace.
    Time O(len(a)*len(b)), space O(min(len(a), len(b))) with rolling rows.
    """
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            if ca == cb:
                cur.append(prev[j - 1])
            else:
                cur.append(1 + min(prev[j], cur[-1], prev[j - 1]))
        prev = cur
    return prev[-1]

def knapsack_01(values: List[int], weights: List[int], capacity: int) -> int:
    """
    0-1 knapsack maximum value with weight limit.
    Use when items are indivisible.
    Time O(n*capacity), space O(capacity).
    """
    n = len(values)
    dp = [0] * (capacity + 1)
    for i in range(n):
        v, w = values[i], weights[i]
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


if __name__ == "__main__":
    assert coin_change_min([1,2,5], 11) == 3
    assert lis_length([10,9,2,5,3,7,101,18]) == 4
    assert edit_distance("kitten","sitting") == 3
    assert knapsack_01([60,100,120], [10,20,30], 50) == 220
    print("dynamic_programming sanity passed")
