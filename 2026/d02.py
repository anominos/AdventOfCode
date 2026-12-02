# flake8: noqa

*a, b = __file__.split("/")
b = b.split(".")[0]
a = "/".join(a)

l = []
import re
def func(x):
    # return [*map(int, re.findall(r"-?\d+",x)),]
    return str((x))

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

order = "roygbv"
s = l[0]

c = 0
prev = 0
for i in s:
    idx = order.index(i)
    if idx == prev:
        c += 6
    else:
        c += (idx - prev + 6) % 6
    prev = idx
print(c)

sort = "rvbgyo"

c = 0
prev = 0
for i in sorted(s, key=sort.index):
    idx = order.index(i)
    if idx == prev:
        c += 6
    else:
        c += (idx - prev + 6) % 6
    prev = idx
print(c)