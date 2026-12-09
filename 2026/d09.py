# flake8: noqa

*a, b = __file__.split("/")
b = b.split(".")[0]
a = "/".join(a)

l = []
import re
def func(x):
    # return [*map(int, re.findall(r"-?\d+",x)),]
    return list((x))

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

UP, RIGHT, DOWN, LEFT = ADJ_DIRS

def get(i, j, di, dj, l):
    if 0<=i+di<len(l) and 0<=j+dj<len(l[i]):
        return l[i+di][j+dj]
    else:
        return "#"

d_poss = {}
change = True
while change:
    change = False
    for i in range(len(l)):
        for j in range(len(l[i])):
            if l[i][j] == ".":
                possible = set("|-F7LJ")
                if up:=get(i, j, *UP, l):
                    match up:
                        case "|" | "F" | "7":
                            out = "-F7"
                        case "-" | "L" | "J" | "#":
                            out = "|LJ"
                        case _:
                            out = ""
                    for g in out:
                        if g in possible:
                            possible.remove(g)
                if down:=get(i, j, *DOWN, l):
                    match down:
                        case "|" | "L" | "J":
                            out = "-LJ"
                        case "-" | "F" | "7" | "#":
                            out = "|F7"
                        case _:
                            out = ""
                    for g in out:
                        if g in possible:
                            possible.remove(g)
                if left:=get(i, j, *LEFT, l):
                    match left:
                        case "|" | "7" | "J" | "#":
                            out = "-7J"
                        case "-" | "F" | "L":
                            out = "|FL"
                        case _:
                            out = ""
                    for g in out:
                        if g in possible:
                            possible.remove(g)
                if right:=get(i, j, *RIGHT, l):
                    match right:
                        case "-" | "7" | "J":
                            out = "|7J"
                        case "|" | "F" | "L" | "#":
                            out = "-FL"
                        case _:
                            out = ""
                    for g in out:
                        if g in possible:
                            possible.remove(g)

                if len(possible) == 1:
                    l[i][j] = possible.pop()
                    change = True

                d_poss[i, j] = possible
            else:
                if (i, j) in d_poss: del d_poss[i, j]

base = dict(zip("|-F7LJ.#", [2, 3, 5, 7, 11, 13, 0, 0]))
c=0
for i in range(len(l)):
    for j in range(len(l[i])):
        c+=base[l[i][j]] * (1 + i + j*1000)
print(c)


def get2(i, j, di, dj, l, d):
    if 0<=i+di<len(l) and 0<=j+dj<len(l[i]):
        if (i+di, j+dj) in d and l[i+di][j+dj] == ".":
            return d[i+di, j+dj]
        return {l[i+di][j+dj]}
    else:
        return {"#"}

dsu = {}
for i in range(len(l)):
    for j in range(len(l[i])):
        dsu[i, j] = (i, j)

def dsu_get(x):
    if dsu[x] == x:
        return x
    dsu[x] = dsu_get(dsu[x])
    return dsu[x]

def merge(a, b):
    if b > a:
        a, b = b, a
    dsu[dsu_get(b)] = dsu_get(a)


adj_chr = dict(zip(
    "|-F7LJ",
    [(UP, DOWN), (LEFT, RIGHT), (RIGHT, DOWN), (LEFT, DOWN), (UP, RIGHT), (UP, LEFT)]
))

for i in range(len(l)):
    for j in range(len(l[i])):
        if l[i][j] in adj_chr:
            for di, dj in adj_chr[l[i][j]]:
                merge((i+di, j+dj), (i, j))

change = True
while change:
    change = False
    for i in range(len(l)):
        for j in range(len(l[i])):
            if l[i][j] == ".":
                possible = set("|-F7LJ")
                if up:=get2(i, j, *UP, l, d_poss):
                    if up.issubset({"|", "F", "7"}):
                        out = "-F7"
                    elif up.issubset({"-", "L", "J", "#"}):
                        out = "|LJ"
                    else:
                        out = ""
                    for g in out:
                        if g in possible:
                            possible.remove(g)
                if down:=get2(i, j, *DOWN, l, d_poss):
                    if down.issubset({"|", "L", "J"}):
                        out = "-LJ"
                    elif down.issubset({"-", "F", "7", "#"}):
                        out = "|F7"
                    else:
                        out = ""
                    for g in out:
                        if g in possible:
                            possible.remove(g)
                if left:=get2(i, j, *LEFT, l, d_poss):
                    if left.issubset({"|", "7", "J", "#"}):
                        out = "-7J"
                    elif left.issubset({"-", "F", "L"}):
                        out = "|FL"
                    else:
                        out = ""
                    for g in out:
                        if g in possible:
                            possible.remove(g)
                if right:=get2(i, j, *RIGHT, l, d_poss):
                    if right.issubset({"-", "7", "J"}):
                        out = "|7J"
                    elif right.issubset({"|", "F", "L", "#"}):
                        out = "-FL"
                    else:
                        out = ""
                    for g in out:
                        if g in possible:
                            possible.remove(g)

                if not change and len(possible) > 1:
                    for x in possible.copy():
                        a, b = adj_chr[x]
                        aa = i+a[0], j+a[1]
                        bb = i+b[0], j+b[1]
                        if dsu_get(aa) == dsu_get(bb):
                            possible.remove(x)

                if len(possible) == 1:
                    # print(i,j, possible)
                    l[i][j] = possible.pop()
                    a, b = adj_chr[l[i][j]]
                    aa = i+a[0], j+a[1]
                    bb = i+b[0], j+b[1]
                    merge(aa, (i, j))
                    merge(bb, (i, j))
                    change = True

                d_poss[i, j] = possible
            else:
                if (i, j) in d_poss: del d_poss[i, j]

# print(d_poss)
base = dict(zip("|-F7LJ.#", [2, 3, 5, 7, 11, 13, 0, 0]))
c=0
for i in range(len(l)):
    for j in range(len(l[i])):
        c+=base[l[i][j]] * (1 + i + j*1000)
print(c)

# for x in l:
#     print("".join(x))



# def get_poss(i, j, d):
#     possible = set("|-F7LJ")
#     if up:=get2(i, j, *UP, l, d):
#         match up:
#             case "|" | "F" | "7":
#                 out = "-F7"
#             case "-" | "L" | "J" | "#":
#                 out = "|LJ"
#             case _:
#                 out = ""
#         for g in out:
#             if g in possible:
#                 possible.remove(g)
#     if down:=get2(i, j, *DOWN, l, d):
#         match down:
#             case "|" | "L" | "J":
#                 out = "-LJ"
#             case "-" | "F" | "7" | "#":
#                 out = "|F7"
#             case _:
#                 out = ""
#         for g in out:
#             if g in possible:
#                 possible.remove(g)
#     if left:=get2(i, j, *LEFT, l, d):
#         match left:
#             case "|" | "7" | "J" | "#":
#                 out = "-7J"
#             case "-" | "F" | "L":
#                 out = "|FL"
#             case _:
#                 out = ""
#         for g in out:
#             if g in possible:
#                 possible.remove(g)
#     if right:=get2(i, j, *RIGHT, l, d):
#         match right:
#             case "-" | "7" | "J":
#                 out = "|7J"
#             case "|" | "F" | "L" | "#":
#                 out = "-FL"
#             case _:
#                 out = ""
#         for g in out:
#             if g in possible:
#                 possible.remove(g)

#     return possible

# # for x in l:
# #     print("".join(x))

# adj_chr = dict(zip(
#     "|-F7LJ#",
#     [(UP, DOWN), (LEFT, RIGHT), (RIGHT, DOWN), (LEFT, DOWN), (UP, RIGHT), (UP, LEFT), tuple()]
# ))

# adj_list: dict[tuple[int, int], list[tuple[int, int]]] = {}

# for i in range(len(l)):
#     for j in range(len(l[i])):
#         adj_list[i, j] = []
#         if l[i][j] == "#":
#             del adj_list[i, j]
#         elif l[i][j] != ".":
#             for di, dj in adj_chr[l[i][j]]:
#                 adj_list[i, j].append((i+di, j+dj))
#         else:
#             p = set()
#             for poss in d_poss[i, j]:
#                 p |= set(adj_chr[poss])
#             adj_list[i, j] = [(i+di, j+dj) for di, dj in p]



# targ = len(adj_list)
# print(targ)
# import sys
# sys.setrecursionlimit(32768)
# c=0
# def dfs(x, y, visited):
#     global c
#     c += 1
#     if c%10000 == 0:print(c)
#     visited.add((x, y))
#     if len(visited) == targ:
#         return [(x, y)]
#     for neighbour in adj_list[x, y]:
#         if neighbour in visited:
#             continue
#         if s := dfs(*neighbour, visited):
#             s.append((x, y))
#             return s
#     visited.remove((x, y))
#     return None


# for i in range(len(l)):
#     for j in range(len(l[0])):
#         if l[i][j] != "#":break
# path = (dfs(i, j, set()))
# print(targ)

# for x in path:


# dsu = {}
# for i in

# from copy import deepcopy

# def do(x, y, d):
#     d = deepcopy(d)
#     for v in get_poss(x, y, d):
#         d[x, y] = v
#         v_inv = False
#         if do(x, y, d):
#             for di, dj in adj_chr[v]:
#                 if get2(x, y, di, dj, l, d) == ".":
#                     if not do(x+di, y+dj, d):
#                         v_inv = True
#                         break
#         if v_inv:
#             continue


# done = {}
# for x, y in list(d_poss.keys()):
#     if (x, y) not in done:
#         d = {}

