
"""
sorting.py
Classic sorting algorithms with explanations and stable choices.
Use these to compare performance and trade-offs.
"""

from typing import List, Any

def bubble_sort(a: List[Any]) -> List[Any]:
    """
    Educational only. Simple but slow. O(n^2).
    Use for teaching or for tiny arrays.
    """
    n = len(a)
    a = a[:]
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a

def insertion_sort(a: List[Any]) -> List[Any]:
    """
    Good for nearly sorted arrays. O(n^2) worst case.
    Very small constant factors.
    """
    a = a[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def selection_sort(a: List[Any]) -> List[Any]:
    """
    Predictable swaps count. O(n^2).
    Use when writes are expensive since it does at most n swaps.
    """
    a = a[:]
    n = len(a)
    for i in range(n):
        min_i = i
        for j in range(i + 1, n):
            if a[j] < a[min_i]:
                min_i = j
        a[i], a[min_i] = a[min_i], a[i]
    return a

def merge_sort(a: List[Any]) -> List[Any]:
    """
    Stable sort. O(n log n).
    Use when you need stability or predictable time.
    """
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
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
    """
    Fast average case. O(n log n) average, O(n^2) worst case.
    Use when you need in place speed and do not require stability.
    """
    a = a[:]
    def _qs(lo: int, hi: int) -> None:
        if lo >= hi:
            return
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

    _qs(0, len(a) - 1)
    return a

def heap_sort(a: List[Any]) -> List[Any]:
    """
    In place using heap. O(n log n).
    Use when memory is tight and stability is not needed.
    """
    import heapq
    h = a[:]
    heapq.heapify(h)
    return [heapq.heappop(h) for _ in range(len(h))]


if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]
    assert bubble_sort(data) == sorted(data)
    assert insertion_sort(data) == sorted(data)
    assert selection_sort(data) == sorted(data)
    assert merge_sort(data) == sorted(data)
    assert quick_sort(data) == sorted(data)
    assert heap_sort(data) == sorted(data)
    print("sorting sanity passed")
