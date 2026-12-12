from collections import deque

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
D = {'|': 0b0101, '-': 0b1010, 'F': 0b0110, '7': 0b1100, 'L': 0b0011, 'J': 0b1001}
RD = {mask: x for x, mask in D.items()}
values = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

OBSTRUCTION = '#'
UNKNOWN = '.'

class UF:
    def __init__(self, n, m, num_obs):
        self.m = m
        self.pars = list(range(n * m))
        self.components = n * m - num_obs

    def idx(self, r, c):
        return r * self.m + c

    def find(self, i):
        if self.pars[i] != i:
            self.pars[i] = self.find(self.pars[i])
        return self.pars[i]

    def union(self, ri, ci, rj, cj):
        root_i = self.find(self.idx(ri, ci))
        root_j = self.find(self.idx(rj, cj))
        if root_i != root_j:
            self.pars[root_i] = root_j
            self.components -= 1

    def forms_incomplete_loop(self, ri, ci, rj, cj):
        return self.components > 1 and self.find(self.idx(ri, ci)) == self.find(self.idx(rj, cj))

g = [list(l.strip()) for l in open(0)]
n = len(g)
m = len(g[0])
num_obs = sum(row.count(OBSTRUCTION) for row in g)
uf = UF(n, m, num_obs)

def total_print_time():
    t = 0
    for r, row in enumerate(g):
        for c, cell in enumerate(row):
            t += values.get(cell, 0) * (1000 * c + r + 1)
    return t

def update_uf(r, c):
    x = D[g[r][c]]
    while x:
        b = x & -x
        x -= b
        dr, dc = DIRS[b.bit_length() - 1]
        r2 = r + dr
        c2 = c + dc
        uf.union(r, c, r2, c2)

def flip(b):
    return b << 2 if b < 0b100 else b >> 2

def count_neighbours(r, c, enforce_complete_circuit):
    o = 0
    p = 0
    b = 1
    for dr, dc in DIRS:
        r2 = r + dr
        c2 = c + dc
        if r2 < 0 or r2 >= n or c2 < 0 or c2 >= m:
            o |= b
        elif (x := g[r2][c2]) != UNKNOWN:
            if x == OBSTRUCTION or not (D[x] & flip(b)):
                o |= b
            else:
                p |= b
        elif enforce_complete_circuit and uf.forms_incomplete_loop(r, c, r2, c2):
            o |= b
        b <<= 1
    return o, p

def find_unique_candidate(r, c, enforce_complete_circuit):
    o, p = count_neighbours(r, c, enforce_complete_circuit)
    return RD.get(0b1111 - o) or RD.get(p, UNKNOWN)

def expand(r, c, enforce_complete_circuit=False):
    if r < 0 or r >= n or c < 0 or c >= m or g[r][c] != UNKNOWN:
        return
    res = find_unique_candidate(r, c, enforce_complete_circuit)
    if res != UNKNOWN:
        g[r][c] = res
        update_uf(r, c)
        for dr, dc in DIRS:
            r2 = r + dr
            c2 = c + dc
            expand(r2, c2, enforce_complete_circuit)

# Part 1
for r, row in enumerate(g):
    for c, cell in enumerate(row):
        if cell == UNKNOWN:
            expand(r, c)
        elif cell != OBSTRUCTION:
            update_uf(r, c)
print(total_print_time())

# Part 2
q = deque([(r, c) for r in range(n) for c in range(m) if g[r][c] == UNKNOWN])
while q:
    r, c = q.popleft()
    if g[r][c] != UNKNOWN:
        continue
    expand(r, c, enforce_complete_circuit=True)
    if g[r][c] == UNKNOWN:
        q.append((r, c))
print(total_print_time())
