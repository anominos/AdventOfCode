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

line = {}
for x in l:
    line[x.split()[0]] = x

done = set()
d = {}
for x in l:
    if "is at" in x:
        a, _, _, b = x.split()
        d[a] = tuple(map(int, b.split(",")))

        done.add(a)

todo = []

def populate():
    r = set()
    for x in l:
        if "from" in x:
            a, _, b, _, c = x.split()
            if [a in done, c in done].count(True) == 1:
                todo.append(x)
    for x in l:
        if "between" in x:
            a, _, _, b, _, c = x.split()
            if [a in done, b in done, c in done].count(True) == 2:
                todo.append(x)

populate()
while todo:
    for x in todo:
        if "from" in x:
            a, _, b, _, c = x.split()
            dx, dy = map(int, b.split(","))
            if a in done:
                d[c] = d[a][0]+dx, d[a][1]+dy
                done.add(c)
            else:
                d[a] = d[c][0]-dx, d[c][1]-dy
                done.add(a)
        elif "between" in x:
            a, _, _, b, _, c = x.split()
            if a not in done:
                d[a] = ((d[b][0]+d[c][0])//2, (d[b][1]+d[c][1])//2)
                done.add(a)
            elif b not in done:
                d[b] = (2*d[a][0] - d[c][0], 2*d[a][1] - d[c][1])
                done.add(b)
            else:
                d[c] = (2*d[a][0] - d[b][0], 2*d[a][1] - d[b][1])
                done.add(c)
        else:
            print("BADD")
    todo = []
    populate()
print(d["SHOVEL"])

from z3 import *
vars = {}
s = Solver()
# l = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B
# """.splitlines()
def getvars(a):
    if a not in vars:
        vars[a] = (Real(f"{a}x"), Real(f"{a}y"))
    return vars[a]

for x in l:
    if "from" in x:
        a, _, b, _, c = x.split()
        dx, dy = map(int, b.split(","))

        ax, ay = getvars(a)
        cx, cy = getvars(c)

        s.add(ax == cx + dx)
        s.add(ay == cy + dy)

    elif "between" in x:
        a, _, _, b, _, c = x.split()

        ax, ay = getvars(a)
        bx, by = getvars(b)
        cx, cy = getvars(c)

        s.add(ax - bx == cx - ax)
        s.add(ay - by == cy - ay)
    elif "is at" in x:
        a, _, _, b = x.split()
        cx, cy = tuple(map(int, b.split(",")))
        ax, ay = getvars(a)
        s.add(ax == cx)
        s.add(ay == cy)

print(s.check())
m = s.model()
# print(m)
x = m.evaluate(vars["SHOVEL"][0])
y = m.evaluate(vars["SHOVEL"][1])
print(f"{x},{y}")
x = m.evaluate(vars["X"][0])
y = m.evaluate(vars["X"][1])
print(f"{x},{y}")
# print(cluster)

# with open("input/d07out.txt", "w") as f:
#     wm, hm = d["SHOVEL"]
#     w, h = d["SHOVEL"]
#     for s in d:
#         x, y = d[s]
#         w = max(w, x)
#         h = max(y, h)
#         wm = min(wm, x)
#         hm = min(y, hm)

#     l = [["."]*(w-wm+1) for _ in range(h-hm+1)]
#     for s in d:
#         x, y = d[s]
#         l[y-hm][x-wm] = "#"
#     for x in l:
#         print("".join(x), file=f)