from collections import Counter
import math

c = Counter(map(int, open(0)))
c2 = Counter()
c2.subtract(c)
print(math.prod(k for k, _ in c.most_common(3)))
print(math.prod(k for k, _ in c2.most_common(3)))
