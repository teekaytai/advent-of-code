from bisect import *

ls = [l.strip() for l in open(0)]

# Part 1
acc = 2026
for l in ls:
    exec(l + ' else acc' * ('if' in l))
print(acc)

# Part 2
def f(a, sgn, d):
    if sgn > 0:
        for r in a:
            r[0] += d
            r[1] += d
    else:
        for r in a:
            r[0], r[1] = d - r[1], d - r[0]
        a.reverse()

INF = float('inf')
a = [[-INF, INF, 1]]
for l in ls:
    _, _, x1, _, x2, *cond = l.split()
    if x1 == 'acc':
        sgn = 1
        d = int(x2)
    else:
        sgn = -1
        d = int(x1)
    if not cond:
        f(a, sgn, d)
    else:
        ineq = cond[-2] == '>'
        m = int(cond[-1]) + ineq
        mhi = bisect_left(a, [m, -INF, 0])
        al = a[:mhi]
        ah = []
        if mhi > 0 and a[mhi - 1][1] >= m:
            ah.append([m, al[-1][1], al[-1][2]])
            al[-1][1] = m - 1
        ah += a[mhi:]
        f(ah if ineq else al, sgn, d)
        al.reverse()
        ah.reverse()
        a2 = []
        while al or ah:
            if al and (not ah or ah[-1][0] >= al[-1][0]):
                r = al.pop()
            else:
                r = ah.pop()
            if not a2 or a2[-1][1] < r[0]:
                a2.append(r)
                continue
            l1, h1, c1 = r
            l2, h2, c2 = a2.pop()
            rs = [[min(l1, l2), max(l1, l2) - 1, c2],
                [max(l1, l2), min(h1, h2), c2 + c1],
                [min(h1, h2) + 1, max(h1, h2), c1 if h1 > h2 else c2]]
            a2.extend(r for r in rs if INF > r[0] <= r[1] > -INF)
        a = a2
print(next((c for l, h, c in a if l <= 2026 <= h), 0))
