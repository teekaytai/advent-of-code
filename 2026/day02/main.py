from itertools import pairwise

s = 'oygbvr'
n = len(s)
a = [s.index(c) for c in 'r' + input()]
print(sum((y - x) % n or n for x, y in pairwise(a)))
print((len(a) - 1) * n - (n - 1 - min(a)))
