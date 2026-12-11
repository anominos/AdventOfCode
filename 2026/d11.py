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

acc = 2026
for x in l:
    _, v = x.split("=")
    if "if" in v:
        a, b = v.split("if")
        if eval(b):
            acc = eval(a)
    else:
        acc = eval(v)
print(acc)

def valid(r):
    lb, ub = r
    return lb <= ub

def norm(rs):
    if not rs:return rs
    rs = sorted(rs, key = lambda a: a[1])
    nw = [rs[0]]
    for r in rs[1:]:
        nw.append(r)
        while len(nw) > 1 and nw[-2][1] >= nw[-1][0]-1:
            nw[-2] = (min(nw[-1][0], nw[-2][0]), max(nw[-1][1], nw[-2][1]))
            nw.pop()
    return nw


def get_nums(ln, ranges):
    # given lb and ub before line, return number of possible numbers before this line
    line = ln.split()
    match line[2:]:
        case "acc", "+", x, "if", "acc", "<", v:
            #[lb...ub], sorted
            # acc + X if acc < v
            # if acc >= v: acc
            #
            # if acc - X < v: acc - X
            # [lb...v+X-1] - X, [v..ub],
            x, v = int(x), int(v)
            rs = []
            for (lb, ub) in ranges:
                r1 = (lb-x, min(ub-x, v-1))
                r2 = (max(lb, v), ub)
                if valid(r1):
                    rs.append(r1)
                if valid(r2):
                    rs.append(r2)
        case "acc", "+", x, "if", "acc", ">", v:
            # if acc <= v: acc
            # if acc > v-x: acc-x
            # [lb .. v], [v-x+1, ub]
            rs = []
            x, v = int(x), int(v)
            for (lb, ub) in ranges:
                r1 = (lb, min(ub, v))
                r2 = (max([v+1, lb-x]), ub-x)
                if valid(r1):rs.append(r1)
                if valid(r2): rs.append(r2)
        case x, '-', 'acc', 'if', 'acc', '<', v:
            # if acc >= v: acc
            # if x-acc < v: x-acc
            # - if x-v < acc: x-acc
            # [v..ub] x-[x-v+1..ub]
            rs = []
            x, v = int(x), int(v)
            for (lb, ub) in ranges:
                r1 = (max(lb, v), ub)
                r2 = (x-ub, min(x-lb, x-(x-v+1)))
                if valid(r1):rs.append(r1)
                if valid(r2):rs.append(r2)
        case x, "-", "acc", "if", "acc", ">", v:
            # if acc <= v: acc
            # if x-acc > v: x-acc
            # - if acc < x-v: x-acc
            # [lb..v] x-[lb..x-v-1]
            rs = []
            x, v = int(x), int(v)
            for (lb, ub) in ranges:
                r1 = (lb, min(ub, v))
                r2 = (max(x-(x-v-1), x-ub), x-lb)
                if valid(r1):rs.append(r1)
                if valid(r2):rs.append(r2)
        case "acc", "+", x:
            x = int(x)
            rs = [(i-x, j-x) for i, j in ranges]
        case x, "-", "acc":
            x = int(x)
            rs = [(x-j, x-i) for i, j in ranges]
        case _:
            print(line[2:])
            raise Exception()
    # print(rs)
    # print(line, norm(rs))
    return norm(rs)


acc = [(2026, 2026)]
for i, x in enumerate(l[::-1]):
    acc = get_nums(x, acc)

    # for (lb, ub) in acc:
    #     for g in range(lb, ub+1):
    #         print(g, end=" ")
    #         for x in l[-i-1:]:
    #             _, v = x.split("=")
    #             if "if" in v:
    #                 a, b = v.split("if")
    #                 if eval(b.replace("acc", "g")):
    #                     g = eval(a.replace("acc", "g"))
    #             else:
    #                 g = eval(v.replace("acc", "g"))
    #         print(g)
c=0
for lb, ub in acc:
    c += ub-lb + 1
print(c)

"""

[1...n], sorted
acc + X if acc < v
if acc >= v: acc
if acc - X < v: acc - X
[1...v-X] - X, [v..n],
acc + X if acc > v
[1...v), [v-X...n] - X

X - acc if acc < v



"""