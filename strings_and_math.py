
"""
strings_and_math.py
KMP for exact matching, Sieve of Eratosthenes for primes, Euclid for GCD.
"""
from typing import List

# KMP
def kmp_build_lps(pat: str) -> List[int]:
    lps = [0]*len(pat)
    j = 0
    for i in range(1, len(pat)):
        while j and pat[i] != pat[j]:
            j = lps[j-1]
        if pat[i] == pat[j]:
            j += 1
            lps[i] = j
    return lps

def kmp_search(text: str, pat: str) -> List[int]:
    if not pat: return list(range(len(text)+1))
    lps = kmp_build_lps(pat)
    out: List[int] = []
    j = 0
    for i, ch in enumerate(text):
        while j and ch != pat[j]:
            j = lps[j-1]
        if ch == pat[j]:
            j += 1
            if j == len(pat):
                out.append(i - j + 1)
                j = lps[j-1]
    return out

# Number theory
def sieve(n: int) -> List[int]:
    """
    Returns primes up to and including n.
    """
    if n < 2: return []
    is_p = [True]*(n+1)
    is_p[0] = is_p[1] = False
    p = 2
    while p*p <= n:
        if is_p[p]:
            for x in range(p*p, n+1, p):
                is_p[x] = False
        p += 1
    return [i for i in range(2, n+1) if is_p[i]]

def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a

if __name__ == "__main__":
    assert kmp_search("ababcabcabababd", "ababd") == [10]
    assert sieve(20) == [2,3,5,7,11,13,17,19]
    assert gcd(54, 24) == 6
    print("strings_and_math sanity passed")
