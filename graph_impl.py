#!/usr/bin/env python3
"""Graph library with BFS, DFS, shortest path, components."""
from collections import defaultdict,deque
import heapq
class Graph:
    def __init__(self,directed=False):
        self.adj=defaultdict(list); self.directed=directed
    def add_edge(self,u,v,w=1):
        self.adj[u].append((v,w))
        if not self.directed: self.adj[v].append((u,w))
        if v not in self.adj: self.adj[v]
    def bfs(self,start):
        visited=set(); queue=deque([start]); visited.add(start); order=[]
        while queue:
            node=queue.popleft(); order.append(node)
            for nb,_ in self.adj[node]:
                if nb not in visited: visited.add(nb); queue.append(nb)
        return order
    def dfs(self,start):
        visited=set(); order=[]
        def _dfs(n):
            visited.add(n); order.append(n)
            for nb,_ in self.adj[n]:
                if nb not in visited: _dfs(nb)
        _dfs(start); return order
    def dijkstra(self,start):
        dist={start:0}; pq=[(0,start)]
        while pq:
            d,u=heapq.heappop(pq)
            if d>dist.get(u,float("inf")): continue
            for v,w in self.adj[u]:
                nd=d+w
                if nd<dist.get(v,float("inf")): dist[v]=nd; heapq.heappush(pq,(nd,v))
        return dist
    def components(self):
        visited=set(); comps=[]
        for node in self.adj:
            if node not in visited:
                comp=self.bfs(node); visited.update(comp); comps.append(comp)
        return comps
    def has_cycle(self):
        visited=set(); rec_stack=set()
        def _dfs(n,parent):
            visited.add(n); rec_stack.add(n)
            for nb,_ in self.adj[n]:
                if nb not in visited:
                    if _dfs(nb,n): return True
                elif self.directed and nb in rec_stack: return True
                elif not self.directed and nb!=parent: return True
            rec_stack.discard(n); return False
        for n in self.adj:
            if n not in visited and _dfs(n,None): return True
        return False
if __name__=="__main__":
    g=Graph()
    for u,v,w in [(0,1,4),(0,2,1),(2,1,2),(1,3,1),(2,3,5)]: g.add_edge(u,v,w)
    assert g.bfs(0)==[0,1,2,3]; d=g.dijkstra(0)
    assert d[3]==4; assert len(g.components())==1
    print(f"Dijkstra from 0: {d}"); print("Graph OK")
