
"""
greedy_and_dp.py
Greedy algorithms and dynamic programming classics.
Includes fractional knapsack, activity selection, 0 1 knapsack, LCS, LIS.
"""
from typing import List, Tuple

# Greedy
def fractional_knapsack(items: List[Tuple[int,int]], capacity: int) -> float:
    """
    items is list of (value, weight)
    Returns max value as float.
    Use when fraction of an item is allowed.
    """
    items_sorted = sorted(items, key=lambda x: x[0]/x[1], reverse=True)
    cap = capacity
    value = 0.0
    for v, w in items_sorted:
        if cap == 0: break
        take = min(cap, w)
        value += v * (take / w)
        cap -= take
    return value

def activity_selection(intervals: List[Tuple[int,int]]) -> List[Tuple[int,int]]:
    """
    Max number of non overlapping intervals using earliest finish time rule.
    """
    intervals = sorted(intervals, key=lambda x: x[1])
    res: List[Tuple[int,int]] = []
    end = -10**18
    for s, e in intervals:
        if s >= end:
            res.append((s,e))
            end = e
    return res

# Dynamic Programming
def knapsack_01(values: List[int], weights: List[int], capacity: int) -> int:
    n = len(values)
    dp = [0]*(capacity+1)
    for i in range(n):
        v, w = values[i], weights[i]
        for c in range(capacity, w-1, -1):
            dp[c] = max(dp[c], dp[c-w] + v)
    return dp[capacity]

def lcs_length(a: str, b: str) -> int:
    n, m = len(a), len(b)
    dp = [0]*(m+1)
    for i in range(1, n+1):
        prev = 0
        for j in range(1, m+1):
            cur = dp[j]
            if a[i-1] == b[j-1]:
                dp[j] = prev + 1
            else:
                dp[j] = max(dp[j], dp[j-1])
            prev = cur
    return dp[m]

def lis_length(nums: List[int]) -> int:
    import bisect
    tails: List[int] = []
    for x in nums:
        i = bisect.bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)

if __name__ == "__main__":
    assert round(fractional_knapsack([(60,10),(100,20),(120,30)], 50), 5) == 240.0
    acts = activity_selection([(1,3),(2,5),(4,7),(6,9),(8,10)])
    assert len(acts) == 3
    assert knapsack_01([60,100,120],[10,20,30], 50) == 220
    assert lcs_length("abcde", "ace") == 3
    assert lis_length([10,9,2,5,3,7,101,18]) == 4
    print("greedy_and_dp sanity passed")
