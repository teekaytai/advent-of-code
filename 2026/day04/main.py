def f(s):
    k = 1
    while not all(len(set(s[i::k]) - {'?'}) <= 1 for i in range(k)):
        k += 1
    return k

a = list(map(str.strip, open(0)))
print(sum(map(f, a)))
print(f(''.join(a)))
