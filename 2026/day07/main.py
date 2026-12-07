import math

cons = 'constant'

def C(s):
    return complex(*map(int, s.split(',')))

def S(c):
    return f'{c.real:.0f},{c.imag:.0f}'

eqns = []
for l in map(str.strip, open(0)):
    u, rest = l.split(' is ')
    if rest.startswith('at'):
        p = C(rest.removeprefix('at '))
        eqns.append({u: 1, cons: p})
    elif rest.startswith('between'):
        v, w = rest.removeprefix('between ').split(' and ')
        eqns.append({u: 2, v: -1, w: -1})
    else:
        d, v = rest.split(' from ')
        d = C(d)
        eqns.append({u: 1, v: -1, cons: d})

res = {}
for eq in eqns:
    pivot_col = next((k, v) for k, v in eq.items() if k != cons and not math.isclose(abs(v), 0))
    if pivot_col is None:
        continue
    pivot, v = pivot_col
    for k in eq:
        eq[k] /= v
    for eq2 in eqns:
        if eq2 is eq:
            continue
        r = eq2.get(pivot, 0) / eq[pivot]
        if math.isclose(abs(r), 0):
            continue
        for k, v in eq.items():
            eq2[k] = eq2.get(k, 0) - r * v
    res[pivot] = eq

print(S(res['SHOVEL'][cons]))
if 'X' in res:
    print(S(res['X'][cons]))
