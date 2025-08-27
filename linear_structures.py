
"""
linear_structures.py
Linear data structures with simple APIs and short guidance.
Arrays use Python lists under the hood.
Linked lists include singly, doubly, and circular variants.
Stacks, queues, deques, and priority queues are provided.
"""

import heapq
from collections import deque
from typing import Any, Optional, List

# Arrays are built in as list. Provided helper for binary search in searching_algorithms.py

# Singly Linked List
class SLLNode:
    def __init__(self, val: Any, nxt: Optional["SLLNode"]=None) -> None:
        self.val = val
        self.next = nxt

class SinglyLinkedList:
    """
    Good when many inserts or deletes at head occur, random access is O(n).
    """
    def __init__(self) -> None:
        self.head: Optional[SLLNode] = None

    def push_front(self, x: Any) -> None:
        self.head = SLLNode(x, self.head)

    def pop_front(self) -> Any:
        if not self.head:
            raise IndexError("pop from empty list")
        x = self.head.val
        self.head = self.head.next
        return x

# Doubly Linked List
class DLLNode:
    def __init__(self, val: Any) -> None:
        self.val = val
        self.prev: Optional["DLLNode"] = None
        self.next: Optional["DLLNode"] = None

class DoublyLinkedList:
    """
    Use when you need O(1) deletion with a node pointer.
    """
    def __init__(self) -> None:
        self.head = DLLNode(0)
        self.tail = DLLNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def push_front(self, x: Any) -> DLLNode:
        node = DLLNode(x)
        node.prev, node.next = self.head, self.head.next
        self.head.next.prev = node  # type: ignore
        self.head.next = node
        return node

    def remove(self, node: DLLNode) -> None:
        if node is self.head or node is self.tail:
            raise ValueError("cannot remove sentinels")
        node.prev.next = node.next  # type: ignore
        node.next.prev = node.prev  # type: ignore

# Circular Linked List
class CLLNode:
    def __init__(self, val: Any) -> None:
        self.val = val
        self.next: "CLLNode" = self

class CircularLinkedList:
    """
    Tail points to head. Useful for round robin scenarios.
    """
    def __init__(self) -> None:
        self.tail: Optional[CLLNode] = None

    def insert(self, x: Any) -> None:
        node = CLLNode(x)
        if not self.tail:
            self.tail = node
            node.next = node
        else:
            node.next = self.tail.next
            self.tail.next = node
            self.tail = node

    def iterate(self, k: int) -> list:
        res = []
        if not self.tail:
            return res
        cur = self.tail.next
        for _ in range(k):
            res.append(cur.val)
            cur = cur.next
        return res

# Stack
class Stack:
    def __init__(self) -> None:
        self._a: List[Any] = []
    def push(self, x: Any) -> None:
        self._a.append(x)
    def pop(self) -> Any:
        if not self._a:
            raise IndexError("pop from empty stack")
        return self._a.pop()
    def peek(self) -> Any:
        if not self._a:
            raise IndexError("peek from empty stack")
        return self._a[-1]
    def __len__(self) -> int:
        return len(self._a)

# Queue and Deque
class Queue:
    def __init__(self) -> None:
        self._dq = deque()
    def enqueue(self, x: Any) -> None:
        self._dq.append(x)
    def dequeue(self) -> Any:
        if not self._dq:
            raise IndexError("dequeue from empty queue")
        return self._dq.popleft()
    def __len__(self) -> int:
        return len(self._dq)

class Deque:
    def __init__(self) -> None:
        self._dq = deque()
    def push_front(self, x: Any) -> None:
        self._dq.appendleft(x)
    def push_back(self, x: Any) -> None:
        self._dq.append(x)
    def pop_front(self) -> Any:
        if not self._dq:
            raise IndexError("pop_front from empty deque")
        return self._dq.popleft()
    def pop_back(self) -> Any:
        if not self._dq:
            raise IndexError("pop_back from empty deque")
        return self._dq.pop()
    def __len__(self) -> int:
        return len(self._dq)

# Priority Queue
class PriorityQueue:
    """
    Min priority queue. Use when you need to access the minimum quickly.
    """
    def __init__(self) -> None:
        self._h: List[Any] = []
    def push(self, x: Any) -> None:
        heapq.heappush(self._h, x)
    def pop(self) -> Any:
        if not self._h:
            raise IndexError("pop from empty priority queue")
        return heapq.heappop(self._h)
    def peek(self) -> Any:
        if not self._h:
            raise IndexError("peek from empty priority queue")
        return self._h[0]
    def __len__(self) -> int:
        return len(self._h)

if __name__ == "__main__":
    s = Stack(); s.push(1); s.push(2); assert s.pop() == 2
    q = Queue(); q.enqueue(10); q.enqueue(20); assert q.dequeue() == 10
    d = Deque(); d.push_front(1); d.push_back(2); assert d.pop_back() == 2
    pq = PriorityQueue(); pq.push(5); pq.push(1); assert pq.pop() == 1
    cll = CircularLinkedList(); cll.insert(1); cll.insert(2); assert cll.iterate(3)[:2] == [1,2]
    print("linear_structures sanity passed")
