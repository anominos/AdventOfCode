# flake8: noqa

*a, b = __file__.split("/")
b = b.split(".")[0]
a = "/".join(a)

l = []
from multiprocessing import heap
import re
def func(x):
    # return [*map(int, re.findall(r"-?\d+",x)),]
    return ((x.split("\n\n")))

with open(f"{a}/input/{b}.txt") as f:
    for x in f.read().split("\n\n\n"):
        if x!="":
            l.append(func(x))

from collections import *
import numpy as np
import math
import heapq
from utils import *

DIAG_DIRS = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]  # Clockwise from north for (i,j): l[di][dj]
ADJ_DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # NESW for (i, j): l[di][dj]

def bfs(points, x, goal, mi, mj):
    todo = deque([(1, x)])
    done = {x}
    dists = {}
    while todo:
        d, (ci, cj) = todo.popleft()
        if (ci, cj) in goal:
            dists[ci, cj] = d
        for di, dj in ADJ_DIRS:
            nw = (ci+di, cj+dj)
            if nw in points and nw not in done:
                todo.append((d+1, nw))
                done.add(nw)
    return dists

def process(grid):
    points = set()
    starts = []
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == ".":
                points.add((i, j))
                if i==0 or j == 0 or i == len(grid)-1 or j == len(grid[i])-1:
                    starts.append((i, j))
    assert len(starts) == 4
    # up
    dists = {}
    for i, j in starts:
        dists[(i, j)] = bfs(points, (i, j), starts, len(grid), len(grid[i]))
        del dists[(i, j)][(i,j)]
    return (dists)

dist_arr = {}
recs = {}

for r in l:
    name, rec, mund = r
    name = re.match(r"Room \"(\w)\":", name).group(1)
    rec = rec.splitlines()
    mund = mund.splitlines()
    dists = process(mund)
    dist_arr[name] = dists
    recs[name] = rec
    size = len(rec)
    assert size == len(rec[0]) == len(mund) == len(mund[0])

def expand(level, dist_arr):
    prev_size = size ** level
    new_dist_arr = {}
    for n, r in recs.items():
        new_dist_arr[n] = {}
        points = set()
        for i in range(len(r)):
            for j in range(len(r[0])):
                points.add((i, j))
        starts = []
        for i in range(len(r)):
            for (si, sj) in dist_arr[r[i][0]]:
                if sj == 0:
                    start = (i * prev_size + si, 0)
                    starts.append(start)
            for (si, sj) in dist_arr[r[i][-1]]:
                if sj == prev_size - 1:
                    starts.append((i*prev_size+si, prev_size*size-1))
        for j in range(size):
            for (si, sj) in dist_arr[r[0][j]]:
                if si == 0:
                    start = (0, prev_size*j+sj)
                    starts.append(start)
            for (si, sj) in dist_arr[r[-1][j]]:
                if si == prev_size - 1:
                    starts.append((prev_size*size-1, prev_size*j+sj))
        for start in starts:
            todo = []
            dist = {}
            heapq.heappush(todo, (1, start))
            dist[start] = 1
            done = set()
            while todo:
                d, (ci, cj) = heapq.heappop(todo)
                if d > dist[ci, cj]:
                    continue
                done.add((ci, cj))
                reci, recj, subi, subj = ci//prev_size, cj//prev_size, ci%prev_size, cj % prev_size
                if not(0<=reci<prev_size and 0<=recj<prev_size):
                    continue
                if ci==-1 or cj==-1 or ci == prev_size*size or cj == prev_size*size:
                    continue
                sub_d = dist_arr[r[reci][recj]]
                for (ni, nj), sd in sub_d.get((subi, subj) ,{}).items():
                    nw = (reci*prev_size + ni, recj*prev_size + nj)
                    # if nw not in done and dist.get(nw, float("inf")) > d+sd:
                    #     dist[nw] = d+sd
                    #     heapq.heappush(todo, (d + sd, nw))
                    if ni == 0:
                        nw = (reci*prev_size + ni - 1, recj*prev_size + nj)
                        if nw not in done and dist.get(nw, float("inf")) > d+sd:
                            dist[nw] = d+sd
                            heapq.heappush(todo, (d + sd, nw))
                    if nj == 0:
                        nw = (reci*prev_size + ni, recj*prev_size + nj - 1)
                        if nw not in done and dist.get(nw, float("inf")) > d+sd:
                            dist[nw] = d+sd
                            heapq.heappush(todo, (d + sd, nw))
                    if ni == prev_size - 1:
                        nw = (reci*prev_size + ni + 1, recj*prev_size + nj)
                        if nw not in done and dist.get(nw, float("inf")) > d+sd:
                            dist[nw] = d+sd
                            heapq.heappush(todo, (d + sd, nw))
                    if nj == prev_size - 1:
                        nw = (reci*prev_size + ni , recj*prev_size + nj + 1)
                        if nw not in done and dist.get(nw, float("inf")) > d+sd:
                            dist[nw] = d+sd
                            heapq.heappush(todo, (d + sd, nw))

            def bound(a, b, c):
                return min(max(a[0], c[0]), b[0]-1), min(max(a[1], c[1]), b[1]-1),
            dist = {bound((0,0), (prev_size*size,prev_size*size), (i,j)): d-1
                    for ((i,j), d) in dist.items()
                    if (i==-1 or j==-1 or i==prev_size*size or j==prev_size*size) and (i,j) != start}
            if len(dist) > 0:
                new_dist_arr[n][start] = dist
    return new_dist_arr

for i in range(1, 10):
    dist_arr = expand(i, dist_arr)

mn = float("inf")
for i,x in dist_arr["T"].items():
    if i[1] == 0:
        for j, d in x.items():
            if j[1] == size**10-1:
                mn = min(mn, d)

print(mn-1)