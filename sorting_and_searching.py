
"""
sorting_and_searching.py
Sorting: bubble, selection, insertion, merge, quick, heap, counting, radix.
Searching: linear, binary.
"""
from typing import List, Any

# Sorting
def bubble_sort(a: List[Any]) -> List[Any]:
    a = a[:]
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                swapped = True
        if not swapped:
            break
    return a

def selection_sort(a: List[Any]) -> List[Any]:
    a = a[:]
    n = len(a)
    for i in range(n):
        mi = i
        for j in range(i+1, n):
            if a[j] < a[mi]:
                mi = j
        a[i], a[mi] = a[mi], a[i]
    return a

def insertion_sort(a: List[Any]) -> List[Any]:
    a = a[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key
    return a

def merge_sort(a: List[Any]) -> List[Any]:
    if len(a) <= 1: return a[:]
    mid = len(a)//2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return _merge(left, right)

def _merge(left: List[Any], right: List[Any]) -> List[Any]:
    i = j = 0
    out: List[Any] = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out

def quick_sort(a: List[Any]) -> List[Any]:
    a = a[:]
    def _qs(lo: int, hi: int) -> None:
        if lo >= hi: return
        p = partition(lo, hi)
        _qs(lo, p - 1)
        _qs(p + 1, hi)
    def partition(lo: int, hi: int) -> int:
        pivot = a[hi]
        i = lo
        for j in range(lo, hi):
            if a[j] <= pivot:
                a[i], a[j] = a[j], a[i]
                i += 1
        a[i], a[hi] = a[hi], a[i]
        return i
    _qs(0, len(a)-1)
    return a

def heap_sort(a: List[Any]) -> List[Any]:
    import heapq
    h = a[:]
    heapq.heapify(h)
    return [heapq.heappop(h) for _ in range(len(h))]

def counting_sort(a: List[int], max_val: int) -> List[int]:
    cnt = [0]*(max_val+1)
    for x in a: cnt[x] += 1
    out: List[int] = []
    for v in range(max_val+1):
        out.extend([v]*cnt[v])
    return out

def radix_sort(a: List[int], base: int = 10) -> List[int]:
    if not a: return []
    exp = 1
    m = max(a)
    arr = a[:]
    while m // exp > 0:
        arr = _counting_by_digit(arr, base, exp)
        exp *= base
    return arr

def _counting_by_digit(a: List[int], base: int, exp: int) -> List[int]:
    n = len(a)
    out = [0]*n
    cnt = [0]*base
    for x in a:
        d = (x // exp) % base
        cnt[d] += 1
    for i in range(1, base):
        cnt[i] += cnt[i-1]
    for i in range(n-1, -1, -1):
        d = (a[i] // exp) % base
        cnt[d] -= 1
        out[cnt[d]] = a[i]
    return out

# Searching
def linear_search(a: List[Any], target: Any) -> int:
    for i, x in enumerate(a):
        if x == target:
            return i
    return -1

def binary_search(a: List[Any], target: Any) -> int:
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

if __name__ == "__main__":
    data = [5,2,9,1,5,6]
    target = 9
    assert binary_search(sorted(data), target) == sorted(data).index(target)
    sorted_all = [bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort, heap_sort]
    for f in sorted_all:
        assert f(data) == sorted(data)
    assert counting_sort([4,2,2,8,3,3,1], 8) == [1,2,2,3,3,4,8]
    assert radix_sort([170,45,75,90,802,24,2,66]) == sorted([170,45,75,90,802,24,2,66])
    print("sorting_and_searching sanity passed")
