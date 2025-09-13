n = int(input())

# from here

BYRANK = True

parent = [i for i in range(n+1)]
score = [0 for i in range(n+1)]
rank = [0 for i in range(n+1)]

def find(x: int) -> int:
    if x == parent[x]:
        return x
    parent[x] = find(parent[x]) # path compression
    return parent[x]

def union(x: int, y: int) -> None:
    rX, rY = find(x), find(y)
    if rX == rY:
        return
    if BYRANK: # union by rank
        if rank[rX] == rank[rY]:
            rank[rY] += 1
        if rank[rX] > rank[rY]:
            rX, rY = rY, rX
    parent[rX] = rY


def same(x: int, y: int) -> bool:
    return find(x) == find(y)