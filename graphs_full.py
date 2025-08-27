
"""
graphs_full.py
Graph representations and algorithms.
Includes adjacency list and adjacency matrix, BFS, DFS, Dijkstra, Bellman Ford,
Floyd Warshall, Prim, Kruskal, topological sort, and Union Find.
"""
from typing import Any, Dict, List, Tuple, Set
import heapq

# Graph representations
def adjacency_list(edges: List[Tuple[Any, Any, float]], directed: bool = False):
    g: Dict[Any, List[Tuple[Any, float]]] = {}
    for u, v, w in edges:
        g.setdefault(u, []).append((v, w))
        if not directed:
            g.setdefault(v, []).append((u, w))
        else:
            g.setdefault(v, [])
    return g

def adjacency_matrix(nodes: List[Any], edges: List[Tuple[int, int, float]], directed: bool = False):
    n = len(nodes)
    INF = float("inf")
    mat = [[INF]*n for _ in range(n)]
    for i in range(n):
        mat[i][i] = 0.0
    for u, v, w in edges:
        mat[u][v] = min(mat[u][v], w)
        if not directed:
            mat[v][u] = min(mat[v][u], w)
    return mat

# BFS and DFS
def bfs(g: Dict[Any, List[Tuple[Any, float]]], start: Any) -> List[Any]:
    from collections import deque
    seen: Set[Any] = {start}
    out: List[Any] = []
    q = deque([start])
    while q:
        u = q.popleft()
        out.append(u)
        for v, _ in g.get(u, []):
            if v not in seen:
                seen.add(v)
                q.append(v)
    return out

def dfs(g: Dict[Any, List[Tuple[Any, float]]], start: Any) -> List[Any]:
    seen: Set[Any] = set()
    order: List[Any] = []
    stack = [start]
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        order.append(u)
        for v, _ in reversed(g.get(u, [])):
            if v not in seen:
                stack.append(v)
    return order

# Dijkstra
def dijkstra(g: Dict[Any, List[Tuple[Any, float]]], start: Any) -> Dict[Any, float]:
    dist: Dict[Any, float] = {start: 0.0}
    pq: List[Tuple[float, Any]] = [(0.0, start)]
    seen: Set[Any] = set()
    while pq:
        d, u = heapq.heappop(pq)
        if u in seen:
            continue
        seen.add(u)
        for v, w in g.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist

# Bellman Ford
def bellman_ford(nodes: List[Any], edges: List[Tuple[Any, Any, float]], source: Any):
    dist = {v: float("inf") for v in nodes}
    dist[source] = 0.0
    for _ in range(len(nodes) - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    # detect negative cycle
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            raise ValueError("negative cycle detected")
    return dist

# Floyd Warshall
def floyd_warshall(mat: List[List[float]]) -> List[List[float]]:
    n = len(mat)
    dist = [row[:] for row in mat]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist

# Union Find
class UnionFind:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0]*n
    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb: return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

# Kruskal MST
def kruskal_mst(n: int, edges: List[Tuple[int,int,float]]) -> Tuple[float, List[Tuple[int,int,float]]]:
    uf = UnionFind(n)
    cost = 0.0
    out: List[Tuple[int,int,float]] = []
    for u, v, w in sorted(edges, key=lambda x: x[2]):
        if uf.union(u, v):
            cost += w
            out.append((u, v, w))
    return cost, out

# Prim MST for adjacency list with numeric nodes
def prim_mst(g: Dict[int, List[Tuple[int, float]]], start: int = 0) -> Tuple[float, List[Tuple[int,int,float]]]:
    seen: Set[int] = set([start])
    pq: List[Tuple[float,int,int]] = []
    for v, w in g.get(start, []):
        heapq.heappush(pq, (w, start, v))
    cost = 0.0
    edges: List[Tuple[int,int,float]] = []
    while pq and len(seen) < len(g):
        w, u, v = heapq.heappop(pq)
        if v in seen:
            continue
        seen.add(v)
        cost += w
        edges.append((u, v, w))
        for nv, nw in g.get(v, []):
            if nv not in seen:
                heapq.heappush(pq, (nw, v, nv))
    return cost, edges

# Topological sort for DAG
def topo_sort(g: Dict[Any, List[Tuple[Any, float]]]) -> List[Any]:
    from collections import deque
    indeg = {u: 0 for u in g}
    for u in g:
        for v, _ in g[u]:
            indeg[v] = indeg.get(v, 0) + 1
    q = deque([u for u in indeg if indeg[u] == 0])
    order: List[Any] = []
    while q:
        u = q.popleft()
        order.append(u)
        for v, _ in g.get(u, []):
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    if len(order) != len(indeg):
        raise ValueError("graph has a cycle")
    return order

if __name__ == "__main__":
    edges = [(0,1,1),(1,2,2),(0,2,4),(2,3,1)]
    g = adjacency_list([(0,1,1),(1,2,2),(0,2,4),(2,3,1)] , directed=False)
    assert bfs(g, 0)[0] == 0
    assert dfs(g, 0)[0] == 0
    dist = dijkstra(g, 0)
    assert dist[3] == 4
    nodes = [0,1,2,3]
    bf = bellman_ford(nodes, edges, 0)
    mat = adjacency_matrix(nodes, edges, directed=False)
    fw = floyd_warshall(mat)
    cost_k, _ = kruskal_mst(4, edges)
    cost_p, _ = prim_mst(g, 0)
    order = topo_sort({0:[(1,1)],1:[(2,1)],2:[]})
    print("graphs_full sanity passed")
