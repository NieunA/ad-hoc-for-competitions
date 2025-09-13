import heapq
import sys
import typing
from collections import defaultdict

INF = 10000000000
V, E = map(int, input().split())

# dijkstra: from here

def dijkstra(edges: typing.Sequence[int, int], start: int):

    edges = [[] for _ in range(V + 1)]
    d = [INF for _ in range(V + 1)]
    start = int(input())

    for _ in range(E):
        a, b, w = map(int, input().split())
        edges[a].append((b, w))


    h = [(0, start)]
    d[start] = 0
    while h:
        _, v = heapq.heappop(h)
        adjs = edges[v]
        for adj, w in adjs:
            if d[adj] > d[v] + w:
                d[adj] = min(d[adj], d[v] + w)
                heapq.heappush(h, (d[adj], adj))
