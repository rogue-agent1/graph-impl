#!/usr/bin/env python3
"""Graph data structure with BFS, DFS, Dijkstra, and topological sort."""
import sys, json, heapq
from collections import defaultdict, deque

class Graph:
    def __init__(self, directed=False):
        self.adj = defaultdict(list)
        self.directed = directed
    def add_edge(self, u, v, w=1):
        self.adj[u].append((v, w))
        if not self.directed: self.adj[v].append((u, w))
        if v not in self.adj: self.adj[v]  # ensure node exists
    def bfs(self, start):
        visited, order, q = set(), [], deque([start])
        visited.add(start)
        while q:
            node = q.popleft(); order.append(node)
            for nb, _ in self.adj[node]:
                if nb not in visited: visited.add(nb); q.append(nb)
        return order
    def dfs(self, start):
        visited, order = set(), []
        def _dfs(n):
            visited.add(n); order.append(n)
            for nb, _ in self.adj[n]:
                if nb not in visited: _dfs(nb)
        _dfs(start); return order
    def dijkstra(self, start):
        dist = {start: 0}; heap = [(0, start)]
        while heap:
            d, u = heapq.heappop(heap)
            if d > dist.get(u, float('inf')): continue
            for v, w in self.adj[u]:
                nd = d + w
                if nd < dist.get(v, float('inf')): dist[v] = nd; heapq.heappush(heap, (nd, v))
        return dist
    def topo_sort(self):
        if not self.directed: return None
        in_deg = defaultdict(int)
        for u in self.adj:
            for v, _ in self.adj[u]: in_deg[v] += 1
        q = deque([u for u in self.adj if in_deg[u] == 0])
        order = []
        while q:
            u = q.popleft(); order.append(u)
            for v, _ in self.adj[u]:
                in_deg[v] -= 1
                if in_deg[v] == 0: q.append(v)
        return order if len(order) == len(self.adj) else None

if __name__ == '__main__':
    g = Graph('--directed' in sys.argv)
    if '--demo' in sys.argv:
        for u,v,w in [('A','B',4),('A','C',2),('B','D',3),('C','B',1),('C','D',5),('D','E',1)]:
            g.add_edge(u,v,w)
        print(f"BFS from A: {g.bfs('A')}")
        print(f"DFS from A: {g.dfs('A')}")
        print(f"Dijkstra from A: {g.dijkstra('A')}")
    else:
        print("Graph. Commands: edge <u> <v> [w], bfs <start>, dfs <start>, dijkstra <start>, topo, quit")
        while True:
            try: line = input('> ').split()
            except EOFError: break
            if not line: continue
            if line[0] == 'quit': break
            elif line[0] == 'edge': g.add_edge(line[1],line[2],float(line[3]) if len(line)>3 else 1); print("OK")
            elif line[0] == 'bfs': print(g.bfs(line[1]))
            elif line[0] == 'dfs': print(g.dfs(line[1]))
            elif line[0] == 'dijkstra': print(g.dijkstra(line[1]))
            elif line[0] == 'topo': print(g.topo_sort())
