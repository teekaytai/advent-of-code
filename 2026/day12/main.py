DIRS = [(0, 1), (1, 0), (-1, 0), (0, -1)]

INF = float('inf')

def starts(n):
    m = n // 2
    return [(m, 0), (0, m), (n - 1, m), (m, n - 1)]

def neighbours(n, r, c):
    for dir, (dr, dc) in enumerate(DIRS):
        r2 = r + dr
        c2 = c + dc
        if 0 <= r2 < n and 0 <= c2 < n:
            yield dir, r2, c2

gs = {}
dss = {}
for room in open(0).read().split('\n\n\n'):
    name, grid, mundane = room.split('\n\n')
    k = name[6]
    g = grid.split()
    gs[k] = g
    g0 = mundane.split()
    n = len(g0)
    ds = [[INF] * 4 for _ in range(4)]
    def dfs(i, r, c, pr=-1, pc=-1, d=0):
        if c == 0: ds[i][0] = d
        if r == 0: ds[i][1] = d
        if r == n - 1: ds[i][2] = d
        if c == n - 1: ds[i][3] = d
        for _, r2, c2 in neighbours(n, r, c):
            if r2 == pr and c2 == pc or g0[r2][c2] == '#':
                continue
            dfs(i, r2, c2, r, c, d + 1)
    for i, (R, C) in enumerate(starts(n)):
        dfs(i, R, C)
    dss[k] = ds

for _ in range(9):
    dss2 = {}
    for k, g in gs.items():
        ds = [[INF] * 4 for _ in range(4)]
        def dfs(i, r, c, dir, pr=-1, pc=-1, d=0):
            if c == 0: ds[i][0] = min(ds[i][0], d + dss[g[r][c]][dir][0])
            if r == 0: ds[i][1] = min(ds[i][1], d + dss[g[r][c]][dir][1])
            if r == n - 1: ds[i][2] = min(ds[i][2], d + dss[g[r][c]][dir][2])
            if c == n - 1: ds[i][3] = min(ds[i][3], d + dss[g[r][c]][dir][3])
            for dir2, r2, c2 in neighbours(n, r, c):
                if r2 == pr and c2 == pc:
                    continue
                d2 = d + dss[g[r][c]][dir][3 - dir2] + 1
                if d2 == INF:
                    continue
                dfs(i, r2, c2, dir2, r, c, d2)
        for i, (R, C) in enumerate(starts(n)):
            dfs(i, R, C, i)
        dss2[k] = ds
    dss = dss2

print(dss['T'][0][3])
