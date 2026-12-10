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
    for x in f.read().split("\n\n"):
        if x!="":
            l.append(func(x))

from collections import *
import numpy as np
import math
from utils import *

DIAG_DIRS = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]  # Clockwise from north for (i,j): l[di][dj]
ADJ_DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # NESW for (i, j): l[di][dj]

def parse_reg(reg):
    reg = reg.splitlines()
    l = []
    starts = []
    ends = []
    for x in range(len(reg)):
        for y in range(len(reg[x])):
            if reg[x][y] != "#":
                l.append((x, y))
            if reg[x][y] == "@":
                starts.append((x, y))
            if reg[x][y] == "S":
                ends.append((x, y))
    return l, starts, ends

def solve(grid, s, e):
    grid = set(grid)
    visited = {s}
    todo = [(s, 0)]
    prev = {}
    while todo:
        nw = []
        for (x, y), d in todo:
            if (x, y) == e or (x, y) in e: return d, prev
            for dx, dy in ADJ_DIRS:
                if (x+dx, y+dy) not in visited and (x+dx, y+dy) in grid:
                    prev[x+dx, y+dy] = (x, y)
                    nw.append(((x+dx, y+dy), d+1))
                    visited.add((x+dx, y+dy))
        todo = nw
    raise Exception()

import heapq
def heur(ss, es, scores):
    return max(scores[i] for i in ss)

def solve2(grid, ss, es, scores):
    grid = set(grid)
    ss = tuple(ss)
    es = tuple(es)
    fs = {ss: heur(ss, es, scores)}
    gs = {ss: 0}
    todo = [(0, ss)]   # f, ss
    done = set()
    while todo:
        f, poss = heapq.heappop(todo)
        # if poss in done:
        #     continue
        done.add(poss)
        if poss == es: return gs[poss]
        t_g = gs[poss] + 1
        for dx, dy in ADJ_DIRS:
            new_poss = tuple((x+dx, y+dy) if ((x+dx, y+dy) in grid) else (x, y) for x, y in poss)
            if t_g < gs.get(new_poss, 1e9):
                gs[new_poss] = t_g
                fs[new_poss] = t_g + heur(new_poss, es, scores)
                heapq.heappush(todo, (fs[new_poss], new_poss))
    raise Exception()

cc=1
ccc = 1
for reg in l:
    c=0
    grid, starts, ends = parse_reg(reg)
    paths = []
    for s, e in zip(starts, ends):
        a, prev = solve(grid, s, e)
        # path = [e]
        # while path[-1] != s:
        #     path.append(prev[path[-1]])
        # paths.append(path)
        c += a
    scores = {}
    for x in grid:
        scores[x], _ = solve(grid, x, ends)
    cc *= c
    ccc *= solve2(grid, starts, ends, scores)
print(cc)
print(ccc)

# ins = "RRRRDLLLLDDDDRRRRUULLUURRRRDLLDDRRUULLLLDDDDRRRUURRDDRR"
# d = dict(zip("URDL", ADJ_DIRS))
# reg = l[0]
# grid, starts, ends = parse_reg(reg)
# for s in ins:
#     dx, dy = d[s]
#     starts = tuple((x+dx, y+dy) if ((x+dx, y+dy) in grid) else (x, y) for x, y in starts)

#     gr = reg.splitlines()
#     gr = [x.replace("@", ".") for x in gr]
#     for i, x in enumerate(gr):
#         ll = list(x)
#         for j, y in enumerate(ll):
#             if (i, j) in starts and (i, j) in ends:
#                 print(end="A")

#             elif (i, j) in starts:
#                 print(end="@")
#             else:
#                 print(end=y)
#         print()
# print(len(ins))





# 28273550 * slow
"""
#########################################################################
#@....#@#...#@....#@....#@....#@#...#@....#@#...#@..#.#@..#.#@..#.#@....#
#.###.#.#.#.#.#####.#####.###.#.#.###.#####.#.#.#.###.#.###.#.###.#.###.#
#.#.#.#.#.#.#.....#.#...#...#.#.#.#.#.....#.#.#.#...#.#.#...#...#.#.#...#
#.#.#.#.###.#.###.#.#.#####.#.#.#.#.#.#####.#.#.#.#.#.#.#.#####.#.#.#####
#.#..S#....S#...#S#....S#...#S#....S#....S#...#S#.#..S#....S#....S#....S#
#########################################################################

LLLLDDDRRRRD
#########################################################################
#.....#.#...#.....#.....#.....#.#...#.....#.#...#...#.#...#.#...#.#.....#
#.###.#.#.#.#@#####@#####.###.#.#.###@#####.#.#.#@###.#@###.#@###.#.###.#
#.#.#.#.#.#.#.....#.#...#...#.#.#.#.#.....#.#.#.#...#.#.#...#...#.#.#..@#
#.#.#.#.###.#.###.#.#.#####.#.#.#.#.#.#####.#.#.#.#.#.#.#.#####.#.#.#####
#.#..A#@...S#...#S#....S#...#A#@...S#....S#@..#S#.#..S#....S#....S#....S#
#########################################################################

 """
