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

l = l[0].split(" ")
def f(ll):
    disp = "0"
    for x in ll:
        if x=="[oct]":
            disp = str(oct(int(disp))[2:])
        elif x == "[bksp]":
            if len(disp) == 1:
                disp = "0"
            else:
                disp = disp[:-1]
        elif m:=re.match(r"\[(\d+)\]", x):
            n = m.group(1)
            if disp == "0":
                disp = n
            else:
                disp += n
        elif m:=re.match(r"\[\*(\d+)\]", x):
            n = m.group(1)
            disp = str(int(disp) * int(n))
        elif m:=re.match(r"\[/(\d+)\]", x):
            n = m.group(1)
            disp = str(int(disp) // int(n))
        elif m:=re.match(r"\[(\d+)->(\d+)\]", x):
            n1 = m.group(1)
            n2 = m.group(2)
            disp = disp.replace(n1, n2)
    return disp

from itertools import product

r = set()
for n in range(0, 4):
    for x in product(l, repeat=n):
        n = f(x)
        r.add(n)
print(sum(map(int, r)))

def step(disp, ins):
    x = ins
    old_disp = disp
    if x=="[oct]":
        disp = str(oct(int(disp))[2:])
    elif x == "[bksp]":
        if len(disp) == 1:
            disp = "0"
        else:
            disp = disp[:-1]
    elif m:=re.match(r"\[(\d+)\]", x):
        n = m.group(1)
        if disp == "0":
            disp = n
        else:
            disp += n
    elif m:=re.match(r"\[\*(\d+)\]", x):
        n = m.group(1)
        disp = str(int(disp) * int(n))
    elif m:=re.match(r"\[/(\d+)\]", x):
        n = m.group(1)
        disp = str(int(disp) // int(n))
    elif m:=re.match(r"\[(\d+)->(\d+)\]", x):
        n1 = m.group(1)
        n2 = m.group(2)
        disp = disp.replace(n1, n2)
    if len(disp) > 4:
        disp = old_disp
    return disp


todo = ["0"]
done = set()

while todo:
    v = todo.pop()
    for i in l:
        next = step(v, i)
        if next not in done:
            done.add(next)
            todo.append(next)

print(sum(map(int, done)))