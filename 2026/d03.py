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

l2 = []
for i in l:
    ll = []
    for j in range(len(i)):
        if i[j] == "#":
            ll.append(j)
    l2.append(ll)

c=0
for i in range(len(l2)):
    a = l2[i]
    for xx in range(len(a)):
        for yy in range(xx+1, len(a)):
            x = a[xx]
            y = a[yy]
            if i + y-x < len(l2):
                b = l2[i+y-x]
                if x in b and y in b:
                    c += 1
print(c)

l3 = []
for i in range(len(l2)):
    for j in range(len(l2[i])):
        l3.append((i, l2[i][j]))

cc=0
for i in range(len(l3)):
    for j in range(i+1, len(l3)):
        x, y = l3[i], l3[j]
        dx = y[0] - x[0]
        dy = y[1] - x[1]

        if (y[0]-dy, y[1]+dx) in l3 and (x[0]-dy, x[1]+dx) in l3:
            cc += 1
print(cc/2)