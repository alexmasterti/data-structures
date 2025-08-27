
"""
hierarchical_structures.py
Trees and heaps with explanations and compact APIs.
Includes Binary Tree, BST, AVL, Red Black Tree (insertion only with recolor and rotations),
Binary Heap, Trie, Segment Tree, Fenwick Tree.
"""
from typing import Any, Optional, List, Dict, Tuple

# Binary Tree Node
class BTNode:
    def __init__(self, val: Any) -> None:
        self.val = val
        self.left: Optional["BTNode"] = None
        self.right: Optional["BTNode"] = None

# Binary Search Tree
class BST:
    def __init__(self) -> None:
        self.root: Optional[BTNode] = None

    def insert(self, key: Any) -> None:
        def _ins(node: Optional[BTNode], key: Any) -> BTNode:
            if not node:
                return BTNode(key)
            if key < node.val:
                node.left = _ins(node.left, key)
            elif key > node.val:
                node.right = _ins(node.right, key)
            return node
        self.root = _ins(self.root, key)

    def inorder(self) -> List[Any]:
        res: List[Any] = []
        def dfs(n: Optional[BTNode]) -> None:
            if not n: return
            dfs(n.left); res.append(n.val); dfs(n.right)
        dfs(self.root)
        return res

# AVL Tree
class AVLNode(BTNode):
    def __init__(self, val: Any) -> None:
        super().__init__(val)
        self.h = 1

class AVLTree:
    """
    Self balancing BST with height log n.
    Use when you need guaranteed log n operations.
    """
    def __init__(self) -> None:
        self.root: Optional[AVLNode] = None

    def height(self, n: Optional[AVLNode]) -> int:
        return n.h if n else 0

    def update(self, n: AVLNode) -> None:
        n.h = 1 + max(self.height(n.left), self.height(n.right))  # type: ignore

    def rotate_right(self, y: AVLNode) -> AVLNode:
        x = y.left  # type: ignore
        T2 = x.right if x else None
        x.right = y  # type: ignore
        y.left = T2
        self.update(y)
        self.update(x)  # type: ignore
        return x  # type: ignore

    def rotate_left(self, x: AVLNode) -> AVLNode:
        y = x.right  # type: ignore
        T2 = y.left if y else None
        y.left = x  # type: ignore
        x.right = T2
        self.update(x)
        self.update(y)  # type: ignore
        return y  # type: ignore

    def balance_factor(self, n: Optional[AVLNode]) -> int:
        return self.height(n.left) - self.height(n.right) if n else 0  # type: ignore

    def insert(self, key: Any) -> None:
        def _ins(node: Optional[AVLNode], key: Any) -> AVLNode:
            if not node:
                return AVLNode(key)
            if key < node.val:
                node.left = _ins(node.left, key)
            elif key > node.val:
                node.right = _ins(node.right, key)
            self.update(node)
            bf = self.balance_factor(node)
            if bf > 1 and key < node.left.val:   # type: ignore
                return self.rotate_right(node)
            if bf < -1 and key > node.right.val: # type: ignore
                return self.rotate_left(node)
            if bf > 1 and key > node.left.val:   # type: ignore
                node.left = self.rotate_left(node.left)  # type: ignore
                return self.rotate_right(node)
            if bf < -1 and key < node.right.val: # type: ignore
                node.right = self.rotate_right(node.right)  # type: ignore
                return self.rotate_left(node)
            return node
        self.root = _ins(self.root, key)

# Red Black Tree (insert only, simplified)
class RBNode(BTNode):
    def __init__(self, val: Any, color: str = "R") -> None:
        super().__init__(val)
        self.color = color
        self.parent: Optional["RBNode"] = None

class RedBlackTree:
    """
    Balanced BST with amortized log n operations.
    Insert implementation includes rotations and recoloring.
    """
    def __init__(self) -> None:
        self.nil = RBNode(None, "B")
        self.root: RBNode = self.nil  # type: ignore

    def left_rotate(self, x: RBNode) -> None:
        y = x.right  # type: ignore
        x.right = y.left
        if y.left != self.nil:
            y.left.parent = x  # type: ignore
        y.parent = x.parent
        if x.parent is None:
            self.root = y  # type: ignore
        elif x is x.parent.left:
            x.parent.left = y  # type: ignore
        else:
            x.parent.right = y  # type: ignore
        y.left = x  # type: ignore
        x.parent = y

    def right_rotate(self, y: RBNode) -> None:
        x = y.left  # type: ignore
        y.left = x.right
        if x.right != self.nil:
            x.right.parent = y  # type: ignore
        x.parent = y.parent
        if y.parent is None:
            self.root = x  # type: ignore
        elif y is y.parent.right:
            y.parent.right = x  # type: ignore
        else:
            y.parent.left = x  # type: ignore
        x.right = y  # type: ignore
        y.parent = x

    def insert(self, key: Any) -> None:
        z = RBNode(key, "R")
        z.left = z.right = self.nil
        y: Optional[RBNode] = None
        x: RBNode = self.root
        while x != self.nil:
            y = x
            if z.val < x.val:
                x = x.left  # type: ignore
            else:
                x = x.right  # type: ignore
        z.parent = y
        if y is None:
            self.root = z
        elif z.val < y.val:
            y.left = z  # type: ignore
        else:
            y.right = z  # type: ignore
        self._insert_fixup(z)

    def _insert_fixup(self, z: RBNode) -> None:
        while z.parent and z.parent.color == "R":
            if z.parent is z.parent.parent.left:  # type: ignore
                y = z.parent.parent.right  # type: ignore
                if y and y.color == "R":
                    z.parent.color = "B"
                    y.color = "B"
                    z.parent.parent.color = "R"  # type: ignore
                    z = z.parent.parent  # type: ignore
                else:
                    if z is z.parent.right:
                        z = z.parent
                        self.left_rotate(z)
                    z.parent.color = "B"
                    z.parent.parent.color = "R"  # type: ignore
                    self.right_rotate(z.parent.parent)  # type: ignore
            else:
                y = z.parent.parent.left  # type: ignore
                if y and y.color == "R":
                    z.parent.color = "B"
                    y.color = "B"
                    z.parent.parent.color = "R"  # type: ignore
                    z = z.parent.parent  # type: ignore
                else:
                    if z is z.parent.left:
                        z = z.parent
                        self.right_rotate(z)
                    z.parent.color = "B"
                    z.parent.parent.color = "R"  # type: ignore
                    self.left_rotate(z.parent.parent)  # type: ignore
        self.root.color = "B"

# Binary Heap as array is native via heapq. For teaching, a thin wrapper:
class MinHeap:
    def __init__(self, a: Optional[List[Any]] = None) -> None:
        import heapq
        self._h = a[:] if a else []
        heapq.heapify(self._h)
    def push(self, x: Any) -> None:
        import heapq; heapq.heappush(self._h, x)
    def pop(self) -> Any:
        import heapq; 
        if not self._h:
            raise IndexError("pop from empty heap")
        return heapq.heappop(self._h)
    def peek(self) -> Any:
        if not self._h:
            raise IndexError("peek from empty heap")
        return self._h[0]

# Trie
class TrieNode:
    def __init__(self) -> None:
        self.children: Dict[str, "TrieNode"] = {}
        self.end = False

class Trie:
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

# Segment Tree for range sum
class SegmentTree:
    """
    Use for range queries and point updates with log n time.
    """
    def __init__(self, arr: List[int]) -> None:
        self.n = len(arr)
        self.size = 1
        while self.size < self.n:
            self.size *= 2
        self.seg = [0] * (2 * self.size)
        for i, v in enumerate(arr):
            self.seg[self.size + i] = v
        for i in range(self.size - 1, 0, -1):
            self.seg[i] = self.seg[2*i] + self.seg[2*i+1]
    def update(self, idx: int, val: int) -> None:
        i = self.size + idx
        self.seg[i] = val
        i //= 2
        while i:
            self.seg[i] = self.seg[2*i] + self.seg[2*i+1]
            i //= 2
    def query(self, l: int, r: int) -> int:
        l += self.size; r += self.size
        res = 0
        while l <= r:
            if l % 2 == 1: res += self.seg[l]; l += 1
            if r % 2 == 0: res += self.seg[r]; r -= 1
            l //= 2; r //= 2
        return res

# Fenwick Tree
class FenwickTree:
    """
    Use for prefix sums with log n point updates.
    """
    def __init__(self, n: int) -> None:
        self.n = n
        self.bit = [0] * (n + 1)
    def add(self, i: int, delta: int) -> None:
        i += 1
        while i <= self.n:
            self.bit[i] += delta
            i += i & -i
    def sum(self, i: int) -> int:
        i += 1
        res = 0
        while i > 0:
            res += self.bit[i]
            i -= i & -i
        return res
    def range_sum(self, l: int, r: int) -> int:
        return self.sum(r) - self.sum(l - 1)

if __name__ == "__main__":
    bst = BST()
    for x in [5,3,7,2,4,6,8]: bst.insert(x)
    assert bst.inorder() == [2,3,4,5,6,7,8]
    avl = AVLTree()
    for x in [10,20,30,40,50,25]: avl.insert(x)
    trie = Trie(); trie.insert("cat"); assert trie.search("cat")
    st = SegmentTree([1,2,3,4]); assert st.query(1,3) == 9; st.update(2,10); assert st.query(1,3) == 16
    fw = FenwickTree(5); fw.add(0,1); fw.add(1,2); assert fw.range_sum(0,1) == 3
    print("hierarchical_structures sanity passed")
