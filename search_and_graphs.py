
"""
search_and_graphs.py
Search, traversal, and shortest path algorithms.
Use BFS for shortest path in unweighted graphs.
Use DFS for reachability, cycle checks, and topological sort.
Use Dijkstra when edge weights are non negative.
"""

from collections import deque
import heapq
from typing import Any, Dict, List, Optional, Tuple, Set

Graph = Dict[Any, List[Tuple[Any, float]]]

def bfs_levels(graph: Graph, start: Any) -> List[List[Any]]:
    """
    Level order traversal that returns nodes grouped by distance.
    Good for computing shortest path length in an unweighted graph.
    """
    seen: Set[Any] = {start}
    out: List[List[Any]] = []
    q = deque([start])
    while q:
        level_size = len(q)
        level = []
        for _ in range(level_size):
            u = q.popleft()
            level.append(u)
            for v, _ in graph.get(u, []):
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        out.append(level)
    return out

def dfs(graph: Graph, start: Any) -> List[Any]:
    """
    Depth first traversal with explicit stack.
    Good for reachability and time of entry problems.
    """
    seen: Set[Any] = set()
    order: List[Any] = []
    stack = [start]
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        order.append(u)
        for v, _ in reversed(graph.get(u, [])):
            if v not in seen:
                stack.append(v)
    return order

def dijkstra(graph: Graph, start: Any) -> Dict[Any, float]:
    """
    Single source shortest paths with non negative edges.
    Returns distance map.
    """
    dist: Dict[Any, float] = {start: 0.0}
    pq: List[Tuple[float, Any]] = [(0.0, start)]
    seen: Set[Any] = set()
    while pq:
        d, u = heapq.heappop(pq)
        if u in seen:
            continue
        seen.add(u)
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist

def reconstruct_path(prev: Dict[Any, Any], end: Any) -> List[Any]:
    path = []
    cur = end
    while cur in prev:
        path.append(cur)
        cur = prev[cur]
    path.append(cur)
    return list(reversed(path))

def dijkstra_with_path(graph: Graph, start: Any, end: Any) -> Tuple[float, List[Any]]:
    """
    Variant that also returns one shortest path.
    """
    dist: Dict[Any, float] = {start: 0.0}
    prev: Dict[Any, Any] = {}
    pq: List[Tuple[float, Any]] = [(0.0, start)]
    seen: Set[Any] = set()
    while pq:
        d, u = heapq.heappop(pq)
        if u in seen:
            continue
        if u == end:
            return d, reconstruct_path(prev, end)
        seen.add(u)
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    return float("inf"), []


if __name__ == "__main__":
    g: Graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": []
    }
    assert bfs_levels(g, "A")[0] == ["A"]
    order = dfs(g, "A")
    assert set(order) == {"A","B","C","D"}
    d, path = dijkstra_with_path(g, "A", "D")
    assert d == 4 and path == ["A","B","C","D"]
    print("search_and_graphs sanity passed")
