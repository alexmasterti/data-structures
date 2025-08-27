
"""
paradigms_and_backtracking.py
Demonstrations of recursion, divide and conquer, backtracking, branch and bound,
and a geometric algorithm for convex hull using monotonic chain.
"""
from typing import List, Tuple

# Recursion example: factorial
def factorial(n: int) -> int:
    """
    Simple recursion sample. Use recursion when subproblems naturally call themselves.
    """
    if n <= 1: return 1
    return n * factorial(n-1)

# Divide and conquer example: maximum subarray sum
def max_subarray_divide_and_conquer(a: List[int]) -> int:
    def helper(lo: int, hi: int) -> int:
        if lo == hi: return a[lo]
        mid = (lo + hi) // 2
        left = helper(lo, mid)
        right = helper(mid+1, hi)
        best_left = cur = 0
        for i in range(mid, lo-1, -1):
            cur += a[i]; best_left = max(best_left, cur)
        best_right = cur = 0
        for i in range(mid+1, hi+1):
            cur += a[i]; best_right = max(best_right, cur)
        cross = best_left + best_right
        return max(left, right, cross)
    return helper(0, len(a)-1)

# Backtracking example: N queens, return count of solutions
def n_queens_count(n: int) -> int:
    cols = set()
    diag1 = set()
    diag2 = set()
    count = 0
    def place(r: int) -> None:
        nonlocal count
        if r == n:
            count += 1
            return
        for c in range(n):
            if c in cols or (r-c) in diag1 or (r+c) in diag2:
                continue
            cols.add(c); diag1.add(r-c); diag2.add(r+c)
            place(r+1)
            cols.remove(c); diag1.remove(r-c); diag2.remove(r+c)
    place(0)
    return count

# Branch and bound example: 0 1 knapsack with upper bound by fractional fill
def knapsack_branch_and_bound(values: List[int], weights: List[int], capacity: int) -> int:
    items = sorted(list(zip(values, weights)), key=lambda x: x[0]/x[1], reverse=True)
    best = 0
    n = len(items)
    def bound(i: int, w: int, v: int) -> float:
        if w >= capacity:
            return v
        total = v
        cur_w = w
        j = i
        while j < n and cur_w + items[j][1] <= capacity:
            total += items[j][0]
            cur_w += items[j][1]
            j += 1
        if j < n:
            rem = capacity - cur_w
            total += items[j][0] * (rem / items[j][1])
        return total
    def dfs(i: int, w: int, v: int) -> None:
        nonlocal best
        if i == n:
            best = max(best, v); return
        if bound(i, w, v) <= best:
            return
        # take item if fits
        if w + items[i][1] <= capacity:
            dfs(i+1, w + items[i][1], v + items[i][0])
        # skip item
        dfs(i+1, w, v)
    dfs(0, 0, 0)
    return best

# Convex Hull: Monotonic chain, returns hull in counter clockwise order
def convex_hull(points: List[Tuple[int,int]]) -> List[Tuple[int,int]]:
    points = sorted(set(points))
    if len(points) <= 1:
        return points
    def cross(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lower = []
    for p in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]

if __name__ == "__main__":
    assert factorial(5) == 120
    assert n_queens_count(4) == 2
    assert knapsack_branch_and_bound([60,100,120],[10,20,30], 50) == 220
    hull = convex_hull([(0,0),(1,1),(2,2),(2,0),(2,4),(3,3)])
    print("paradigms_and_backtracking sanity passed")
