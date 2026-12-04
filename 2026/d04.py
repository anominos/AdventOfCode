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
c=0
for x in l:
    for length in range(1, len(x)):
        f = True
        for start in range(length):
            s = set(x[start::length])
            if "?" in s:
                s.remove("?")
            if len(s)>1:
                f = False
                break
        if f:
            # print(x, length)
            c += length
            break
    else:
        c += len(x)
print(c)

c=0
x = "".join(l)
for length in range(1, len(x)):
    f = True
    for start in range(length):
        s = set(x[start::length])
        if "?" in s:
            s.remove("?")
        if len(s)>1:
            f = False
            break
    if f:
        # print(x, length)
        c += length
        break
else:
    c += len(x)
print(c)