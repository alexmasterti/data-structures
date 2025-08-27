
"""
strings_algorithms.py
String matching and hashing utilities.
Use KMP when you need linear time exact match with preprocessed pattern.
Use Rabin Karp when rolling hash is useful or when you search many patterns with a bloom filter style idea.
"""

from typing import List

def kmp_build_lps(pat: str) -> List[int]:
    """
    Build longest prefix suffix table for KMP.
    lps[i] is length of longest proper prefix that is also suffix for pat[:i+1].
    """
    lps = [0] * len(pat)
    j = 0
    for i in range(1, len(pat)):
        while j and pat[i] != pat[j]:
            j = lps[j - 1]
        if pat[i] == pat[j]:
            j += 1
            lps[i] = j
    return lps

def kmp_search(text: str, pat: str) -> List[int]:
    """
    Return all starting indices where pat occurs in text.
    Time O(n + m).
    """
    if not pat:
        return list(range(len(text) + 1))
    lps = kmp_build_lps(pat)
    out: List[int] = []
    j = 0
    for i, ch in enumerate(text):
        while j and ch != pat[j]:
            j = lps[j - 1]
        if ch == pat[j]:
            j += 1
            if j == len(pat):
                out.append(i - j + 1)
                j = lps[j - 1]
    return out

def rabin_karp(text: str, pat: str, base: int = 256, mod: int = 10**9 + 7) -> List[int]:
    """
    Rolling hash exact match.
    Expected O(n + m). Worst case degenerates when many collisions happen.
    """
    n, m = len(text), len(pat)
    if m == 0:
        return list(range(n + 1))
    if m > n:
        return []
    hpat = 0
    hwin = 0
    power = 1
    for _ in range(m - 1):
        power = (power * base) % mod
    for i in range(m):
        hpat = (hpat * base + ord(pat[i])) % mod
        hwin = (hwin * base + ord(text[i])) % mod
    out: List[int] = []
    for i in range(n - m + 1):
        if hpat == hwin:
            if text[i:i+m] == pat:
                out.append(i)
        if i < n - m:
            hwin = (hwin - ord(text[i]) * power) % mod
            hwin = (hwin * base + ord(text[i + m])) % mod
            hwin %= mod
    return out


if __name__ == "__main__":
    assert kmp_search("ababcabcabababd", "ababd") == [10]
    assert rabin_karp("aaaaa", "aa") == [0,1,2,3]
    print("strings_algorithms sanity passed")
