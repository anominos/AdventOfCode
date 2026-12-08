# flake8: noqa

*a, b = __file__.split("/")
b = b.split(".")[0]
a = "/".join(a)

l = []
import re
def func(x):
    # return [*map(int, re.findall(r"-?\d+",x)),]
    return ((x).split(": "))

with open(f"{a}/input/{b}.txt") as f:
    for x in f.read().split("\n"):
        if x!="":
            l.append(func(x))

from collections import *
import numpy as np
import math
from utils import *

DIAG_DIRS = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]  # Clockwise from north for (i,j): l[di][dj]
ADJ_DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # NESW for (i, j): l[di][dj]

seed, start, length = map(lambda a: a[1], l)
print(seed, start, length, l)
start, length = int(start), int(length)
s = seed
idx = 1
while len(s) < start+length:
    s += s[idx-1:idx-1+idx][::-1]
    idx+=1

print(s[start-1:-1+start+length])

s = seed
tlength = start+length + 100000000000000
ll = []
targ = len(s)
steps = 0
while targ < tlength:
    ll.append((targ, steps)) # out_idx, in_idx
    steps += 1
    targ += steps
# print(ll)

def get_start_idx(end_idx):
    if end_idx < len(s):
        return end_idx
    for out, inn in ll:
        if out+inn >= end_idx:
            # out+in -> in
            # out + in -1 -> in+1 ...
            return get_start_idx(out + inn - (end_idx) + inn)

for i in range(length):
    print(s[get_start_idx(start+i-1 + 100000000000000)], end="")
print()



# print(steps)
# print(l[-1])
"""

60: 71 = 21: 10
20: 26 = 11: 5
8: 11 = 5: 2

15: 20 = 9: 4

"""