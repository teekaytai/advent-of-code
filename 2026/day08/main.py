from functools import cache

s = input().split()[-1]
n = len(s)
m = int(input().split()[-1])
k = int(input().split()[-1])

@cache
def f(i):
    if i < n:
        return s[i]
    i -= n
    t = int((((8 * i + 1) ** 0.5) - 1) / 2)
    r = i - t * (t + 1) // 2
    return f(t + t - r)

def g(m):
    return ''.join(map(f, range(m - 1, m + k - 1)))

print(g(m))
print(g(m + 100000000000000))
