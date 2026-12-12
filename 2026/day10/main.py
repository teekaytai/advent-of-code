from collections import deque
from heapq import *

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

gs = [[l for l in g.split()] for g in open(0).read().split('\n\n')]
dss = []
res1 = 1
for g in gs:
    n = len(g)
    m = len(g[0])
    ds = [[-1] * m for _ in range(n)]
    t = 0
    for R, row in enumerate(g):
        for C, cell in enumerate(row):
            if cell != 'S':
                continue
            q = deque([(R, C)])
            ds[R][C] = 0
            while q:
                r, c = q.popleft()
                d = ds[r][c]
                if g[r][c] == '@':
                    t += d
                d2 = d + 1
                for dr, dc in DIRS:
                    r2 = r + dr
                    c2 = c + dc
                    if g[r2][c2] == '#' or ds[r2][c2] != -1:
                        continue
                    ds[r2][c2] = d2
                    q.append((r2, c2))
    res1 *= t
    dss.append(ds)
print(res1)

INF = 1000000000
res2 = 1
for g, ds in zip(gs, dss):
    n = len(g)
    m = len(g[0])
    S = tuple((r, c) for r, row in enumerate(g) for c, cell in enumerate(row) if cell == '@')
    k = len(S)
    f0 = max(ds[r][c] for r, c in S)
    fs = {S: f0}
    pq = [(f0, 0, S)]
    done = False
    best = INF
    while pq[0][0] < best:
        f, d, s = heappop(pq)
        if fs[s] != f:
            continue
        d2 = d + 1
        for dr, dc in DIRS:
            s2 = []
            t = 0
            for r, c in s:
                r2 = r + dr
                c2 = c + dc
                if g[r2][c2] == '#':
                    r2 = r
                    c2 = c
                s2.append((r2, c2))
                t += g[r2][c2] == 'S'
            if t == k:
                best = min(best, d2)
                break
            s2 = tuple(s2)
            f2 = d2 + max(ds[r2][c2] for r2, c2 in s2)
            if f2 >= fs.get(s2, INF):
                continue
            fs[s2] = f2
            heappush(pq, (f2, d2, s2))
    res2 *= best
print(res2)
