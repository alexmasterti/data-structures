
"""
data_structures.py
Core data structures with clear APIs, short explanations, and small demos.
Use this module when preparing for interviews or coding tests.
Each class describes when it is the right choice.
"""

from collections import deque
import heapq
from typing import Any, Dict, List, Optional, Tuple

# ---------- Stack ----------

class Stack:
    """
    LIFO container with O(1) push and pop.
    Use a stack when you need to reverse order or when you simulate recursion.
    """
    def __init__(self) -> None:
        self._data: List[Any] = []

    def push(self, x: Any) -> None:
        self._data.append(x)

    def pop(self) -> Any:
        if not self._data:
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self) -> Any:
        if not self._data:
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def __len__(self) -> int:
        return len(self._data)

    def __bool__(self) -> bool:
        return bool(self._data)


# ---------- Queue ----------

class Queue:
    """
    FIFO queue with O(1) enqueue and dequeue amortized.
    Use a queue when you need fair ordering, for example BFS levels.
    """
    def __init__(self) -> None:
        self._dq: deque = deque()

    def enqueue(self, x: Any) -> None:
        self._dq.append(x)

    def dequeue(self) -> Any:
        if not self._dq:
            raise IndexError("dequeue from empty queue")
        return self._dq.popleft()

    def __len__(self) -> int:
        return len(self._dq)

    def __bool__(self) -> bool:
        return bool(self._dq)


# ---------- Deque ----------

class Deque:
    """
    Double ended queue with O(1) pushes and pops on both ends.
    Use a deque for sliding window problems and for monotonic queues.
    """
    def __init__(self) -> None:
        self._dq: deque = deque()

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

    def __bool__(self) -> bool:
        return bool(self._dq)


# ---------- Singly Linked List ----------

class ListNode:
    def __init__(self, val: Any, nxt: Optional["ListNode"]=None) -> None:
        self.val = val
        self.next = nxt

class SinglyLinkedList:
    """
    Singly linked list with O(1) insert at head; search is O(n).
    Use a linked list when you need frequent insert or delete without shifting many elements.
    """
    def __init__(self) -> None:
        self.head: Optional[ListNode] = None

    def push_front(self, val: Any) -> None:
        self.head = ListNode(val, self.head)

    def find(self, val: Any) -> Optional[ListNode]:
        cur = self.head
        while cur:
            if cur.val == val:
                return cur
            cur = cur.next
        return None

    def delete(self, val: Any) -> bool:
        dummy = ListNode(0, self.head)
        prev, cur = dummy, self.head
        while cur:
            if cur.val == val:
                prev.next = cur.next
                self.head = dummy.next
                return True
            prev, cur = cur, cur.next
        return False


# ---------- Doubly Linked List ----------

class DListNode:
    def __init__(self, val: Any) -> None:
        self.val = val
        self.prev: Optional["DListNode"] = None
        self.next: Optional["DListNode"] = None

class DoublyLinkedList:
    """
    Doubly linked list with O(1) insert or delete when you have a node pointer.
    Use a doubly linked list for LRU cache or when you need O(1) removal from middle.
    """
    def __init__(self) -> None:
        self.head = DListNode(0)
        self.tail = DListNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _insert_between(self, node: DListNode, prev: DListNode, nxt: DListNode) -> None:
        node.prev, node.next = prev, nxt
        prev.next = node
        nxt.prev = node

    def push_front(self, val: Any) -> DListNode:
        node = DListNode(val)
        self._insert_between(node, self.head, self.head.next)  # type: ignore
        return node

    def remove(self, node: DListNode) -> None:
        if node is self.head or node is self.tail:
            raise ValueError("cannot remove sentinel nodes")
        node.prev.next = node.next  # type: ignore
        node.next.prev = node.prev  # type: ignore


# ---------- Binary Search Tree ----------

class BSTNode:
    def __init__(self, key: Any) -> None:
        self.key = key
        self.left: Optional["BSTNode"] = None
        self.right: Optional["BSTNode"] = None

class BST:
    """
    Binary Search Tree for ordered data. Average O(log n) search and insert; worst case O(n).
    Use when you need sorted iteration and ordered operations without building arrays often.
    """
    def __init__(self) -> None:
        self.root: Optional[BSTNode] = None

    def insert(self, key: Any) -> None:
        def _ins(node: Optional[BSTNode], key: Any) -> BSTNode:
            if node is None:
                return BSTNode(key)
            if key < node.key:
                node.left = _ins(node.left, key)
            elif key > node.key:
                node.right = _ins(node.right, key)
            return node
        self.root = _ins(self.root, key)

    def search(self, key: Any) -> bool:
        cur = self.root
        while cur:
            if key == cur.key:
                return True
            cur = cur.left if key < cur.key else cur.right
        return False

    def inorder(self) -> List[Any]:
        res: List[Any] = []
        def _dfs(n: Optional[BSTNode]) -> None:
            if not n: 
                return
            _dfs(n.left)
            res.append(n.key)
            _dfs(n.right)
        _dfs(self.root)
        return res


# ---------- Min Heap ----------

class MinHeap:
    """
    Binary heap with O(log n) push and pop.
    Use a heap for priority scheduling, top-k, and Dijkstra.
    """
    def __init__(self, items: Optional[List[Any]] = None) -> None:
        self._h: List[Any] = items[:] if items else []
        heapq.heapify(self._h)

    def push(self, x: Any) -> None:
        heapq.heappush(self._h, x)

    def pop(self) -> Any:
        if not self._h:
            raise IndexError("pop from empty heap")
        return heapq.heappop(self._h)

    def peek(self) -> Any:
        if not self._h:
            raise IndexError("peek from empty heap")
        return self._h[0]

    def __len__(self) -> int:
        return len(self._h)


# ---------- Disjoint Set Union ----------

class UnionFind:
    """
    Disjoint Set Union with path compression and union by rank.
    Use Union Find for connectivity queries, Kruskal, and cycle detection.
    """
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.count -= 1
        return True


# ---------- Trie ----------

class TrieNode:
    def __init__(self) -> None:
        self.children: Dict[str, "TrieNode"] = {}
        self.end: bool = False

class Trie:
    """
    Prefix tree for fast prefix lookups.
    Use a trie for autocomplete, word search boards, and prefix checks.
    Query time is O(length of word).
    """
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.end = True

    def search(self, word: str) -> bool:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return cur.end

    def starts_with(self, prefix: str) -> bool:
        cur = self.root
        for ch in prefix:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return True


# ---------- Graph (Adjacency List) ----------

class Graph:
    """
    Unweighted or weighted directed graph.
    Use adjacency list for sparse graphs.
    """
    def __init__(self) -> None:
        self.adj: Dict[Any, List[Tuple[Any, float]]] = {}

    def add_edge(self, u: Any, v: Any, w: float = 1.0) -> None:
        self.adj.setdefault(u, []).append((v, w))
        self.adj.setdefault(v, [])

    def neighbors(self, u: Any) -> List[Tuple[Any, float]]:
        return self.adj.get(u, [])


if __name__ == "__main__":
    # tiny sanity check
    s = Stack()
    s.push(1); s.push(2)
    assert s.pop() == 2

    q = Queue()
    q.enqueue(10); q.enqueue(20)
    assert q.dequeue() == 10

    trie = Trie()
    trie.insert("cat")
    assert trie.search("cat") and trie.starts_with("ca")

    bst = BST()
    for x in [5,3,7,2,4,6,8]:
        bst.insert(x)
    assert bst.inorder() == [2,3,4,5,6,7,8]

    uf = UnionFind(5)
    uf.union(0,1); uf.union(1,2)
    assert uf.find(0) == uf.find(2)

    print("data_structures sanity passed")
