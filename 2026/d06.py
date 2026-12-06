# flake8: noqa

*a, b = __file__.split("/")
b = b.split(".")[0]
a = "/".join(a)

l = []
import re
def func(x):
    return [*map(int, re.findall(r"\d+",x)),]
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

adj = defaultdict(set)
for x in l:
    adj[x[0]] |= set(x[1:])
    for y in x[1:]:
        adj[y].add(x[0])

corners = []
for k in adj.keys():
    if len(adj[k]) == 2:
        corners.append(k)
assert len(corners) == 4

def bfs(start):
    todo = deque([(start, 0)])
    done = {start}
    dists = {}
    while todo:
        x, d = todo.pop()
        # print(todo)
        dists[x] = d
        for b in adj[x]:
            if b not in done:
                done.add(b)
                todo.appendleft((b, d+1))
    return dists


dists = []
for start in corners:
    dists.append(bfs(start))

mx = set(dists[0].keys())
targ = max(dists[0].values()) // 2

if dists[0][corners[2]] != targ*2:
    dists[2], dists[3] = dists[3], dists[2]
    corners[2], corners[3] = corners[3], corners[2]

for d in dists:
    g = set()
    for x, y in d.items():
        if y == targ:
            g.add(x)
    mx &= g
print(list(mx)[0])

side = {}
for start in dists[0].keys():
    mn = min(
        (x[start], i) for i, x in enumerate(dists)
    )[1]
    side[start] = mn

coords = {}
for start in dists[0].keys():
    # opposite = [(1, 3), (0, 2), (3, 1), (2, 0)]
    # closest = side[start]
    # if start == 513:
    #     print(dists[closest][start])
    #     print(dists[opposite[closest][0]][start])
    # x = (targ - dists[closest][start] - dists[opposite[closest][0]][start]) // 2
    # y = (targ - dists[closest][start] - dists[opposite[closest][1]][start]) // 2
    # x = (targ - dists[closest][start] + dists[opposite[closest][1]][start] - targ) // 2
    # signs = [(-1, -1), (-1, 1), (1, 1), (1, -1)]
    # coords[start] = (x * signs[closest][0], y * signs[closest][1])

    x = (dists[0][start] - dists[1][start]+targ)//2
    y = (dists[0][start] + dists[1][start]-targ)//2
    coords[start] = (targ-y + 20, targ-x + 26)

known_coord = [(47,30), (29,59), (56,35)]


print(coords[1])
print(coords[2])
print(coords[3])

print(coords[2026])

"""
x + y = close0
y + 40 - x = far1
"""