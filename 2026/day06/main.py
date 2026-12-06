from collections import defaultdict

g = defaultdict(list)
for l in open(0):
    u, vs = l.split('-')
    u = int(u)
    for v in map(int, vs.split(',')):
        g[u].append(v)
        g[v].append(u)

# Part 1
seen = set()
q = []
for u, vs in g.items():
    if len(vs) != 4:
        seen.add(u)
        q.append(u)
for u in q:
    for v in g[u]:
        if v in seen:
            continue
        seen.add(v)
        q.append(v)
print(q[-1])

# Part 2
corner = next(u for u, vs in g.items() if len(vs) == 2)
ps = {corner: (0, 0)}
u = g[corner][0]
ps[u] = 0, 1
c = 1
while len(g[u]) > 2:
    u = min([v for v in g[u] if v not in ps], key=lambda v: len(g[v]))
    c += 1
    ps[u] = 0, c
q = [*ps]
for u in q:
    r, c = ps[u]
    for v in g[u]:
        if v in ps:
            continue
        ps[v] = r + 1, c
        q.append(v)

# For sample input
# x1, y1 = 11, 20
# x2, y2 = 10, 22
# x3, y3 = 12, 20
# target_id = 7

x1, y1 = 47, 30
x2, y2 = 29, 59
x3, y3 = 56, 35
target_id = 2026

r1, c1 = ps[1]
r2, c2 = ps[2]
r3, c3 = ps[3]
a1 = r1 - r3
b1 = c1 - c3
a2 = r2 - r3
b2 = c2 - c3
i1 = x1 - x3
j1 = y1 - y3
i2 = x2 - x3
j2 = y2 - y3
def det(x1, y1, x2, y2):
    return x1 * y2 - y1 * x2
d = det(a1, b1, a2, b2)
dxr = det(i1, b1, i2, b2) / d
dxc = det(a1, i1, a2, i2) / d
dyr = det(j1, b1, j2, b2) / d
dyc = det(a1, j1, a2, j2) / d
R, C = ps[target_id]
X = x3 + (R - r3) * dxr + (C - c3) * dxc
Y = y3 + (R - r3) * dyr + (C - c3) * dyc
print(f'{X:.0f},{Y:.0f}')
