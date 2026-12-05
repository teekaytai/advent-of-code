buttons = []
for b in input().split():
    if '*' in b:
        buttons.append(int(b[2:-1]).__rmul__)
    elif '/' in b:
        buttons.append(int(b[2:-1]).__rfloordiv__)
    elif '->' in b:
        u, v = b[1:-1].split('->')
        buttons.append(lambda x, u=u, v=v: int(str(x).replace(u, v)))
    elif b == '[oct]':
        buttons.append(lambda x: int(f'{x:o}'))
    elif b == '[bksp]':
        buttons.append((10).__rfloordiv__)
    else:
        v = int(b[1:-1])
        buttons.append(lambda x, v=v: x * 10 + v)

s = {0}
q = {0}
for _ in range(3):
    q2 = set()
    for x in q:
        for f in buttons:
            q2.add(f(x))
    s |= q2
    q = q2
print(sum(s))
while True:
    q2 = set()
    for x in q:
        for f in buttons:
            y = f(x)
            if y < 10000:
                q2.add(y)
    if not q2 - s:
        break
    s |= q2
    q = q2
print(sum(s))
