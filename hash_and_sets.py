
"""
hash_and_sets.py
Hash table and set wrappers, with guidance.
In Python, dict and set are hash based and provide average O(1) operations.
This module adds a simple open addressing map for educational purposes.
"""
from typing import Any, Optional, List, Tuple

_DELETED = object()

class OpenAddressingHashMap:
    """
    Educational hash map with linear probing.
    Use to understand collision resolution.
    """
    def __init__(self, capacity: int = 8) -> None:
        self.n = 0
        self.cap = capacity
        self.slots: List[Tuple[Any, Any] or object or None] = [None] * self.cap

    def _rehash(self) -> None:
        old = self.slots
        self.cap *= 2
        self.slots = [None] * self.cap
        self.n = 0
        for it in old:
            if it and it is not _DELETED:
                k, v = it  # type: ignore
                self[k] = v

    def __setitem__(self, key: Any, val: Any) -> None:
        if (self.n + 1) / self.cap > 0.7:
            self._rehash()
        i = hash(key) % self.cap
        while self.slots[i] not in (None, _DELETED):
            k, _ = self.slots[i]  # type: ignore
            if k == key:
                self.slots[i] = (key, val)
                return
            i = (i + 1) % self.cap
        self.slots[i] = (key, val)
        self.n += 1

    def __getitem__(self, key: Any) -> Any:
        i = hash(key) % self.cap
        steps = 0
        while self.slots[i] is not None and steps < self.cap:
            if self.slots[i] is not _DELETED:
                k, v = self.slots[i]  # type: ignore
                if k == key:
                    return v
            i = (i + 1) % self.cap
            steps += 1
        raise KeyError(key)

    def __delitem__(self, key: Any) -> None:
        i = hash(key) % self.cap
        steps = 0
        while self.slots[i] is not None and steps < self.cap:
            if self.slots[i] is not _DELETED:
                k, _ = self.slots[i]  # type: ignore
                if k == key:
                    self.slots[i] = _DELETED
                    self.n -= 1
                    return
            i = (i + 1) % self.cap
            steps += 1
        raise KeyError(key)

