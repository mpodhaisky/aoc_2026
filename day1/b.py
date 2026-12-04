from collections import Counter
from heapq import nsmallest
from math import prod

f = Counter()

for n in open(0).read().strip().split("\n"):
    f[(int(n))]+=1

print(prod(n for _, n in nsmallest(3,[(b, a) for a, b in f.items()])))
