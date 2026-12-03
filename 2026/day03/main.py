g = [l for l in map(str.strip, open(0))]
n = len(g)
m = len(g[0])
t1 = 0
t2 = 0
for r, row in enumerate(g):
    for c, cell in enumerate(row):
        if cell != '#':
            continue
        for k in range(1, min(n - r, m - c)):
            t1 += row[c + k] == g[r + k][c] == g[r + k][c + k] == '#'
        for d1 in range(1, min(n - r, c + 1)):
            for d2 in range(1, min(m - c, n - r - d1)):
                t2 += g[r + d1][c + d2] == g[r + d1 + d2][c + d2 - d1] == g[r + d2][c - d1] == '#'
t2 += t1
print(t1)
print(t2)
