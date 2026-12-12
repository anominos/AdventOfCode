# Advent of Code 2026

I've been kinda sick this last weekend, but nothing stops for advent of code!

(why do i do this to myself...)

## Day 1

1:21/2:40

I'm so rusty I haven't written a single line of python in like 4 months.

For part 1, used `collections.Counter`, which has `.most_common(n)`.

For part 2, used sort with key of the counter.

## Day 2
4:25/5:39

Oof missed r->r = 6 and made a typo.

part 1, each step only cares about the letter before: sum the distances, where the distances is cur_idx - prev_idx with proper modulo-ing

part 2, trivially the optimal solution is to do as many of the same letter as possible, and maximise the transitions. Therefore sort in the order: "rvbgyo"

## Day 3
8:51/14:59

Welp i solved for rectangles not squares.

part 1, I went by rows, so for each pair of rows find how many pairs of numbers are the same. Probably some way better to do this with itertools.permutations or something

part 2, have a list of (x, y) coords, for each pair of coords, the other two squares are x-dy, y+dx, so check if they exist. Apparently this double counts so halve it, maybe because formula works for both the clockwise adjacent and anti-clockwise adjacent to top-left? Also this was slow but orderedset probably is faster, but it finished before i could fix it.

## Day 4

6:13/7:05

If only my code was always bug free

For each string, bruteforce over length of instruction ascending. For a length n, get every nth character starting from all the different starting index. For each start, if all the strings are the same or "?" then that length is valid. Works for both part 1 and 2 (what was intended for 1?)

## Day 5
11:17/17:05

Not bad, if i didn't use combintation_with_replacement instead of product

Part 1: implement the machine. Then bruteforce the possible combination of buttons.

Part 2: implement the new machine, then observe that previous button presses don't matter. Therefore we can treat this as a graph, with nodes being displayed number and edges being buttons. Search on graph with BFS.

## Day 6

10:24/1:00:02

Why can't i do simple math

Part 1: create adjacency lists. Each corner has 2 connections, and we have 4 of them. bfs from each corner to get distances from corners. The cell with the same distance from each corner is the centre.

Part 2: You can find the x, y coordinate based on distances from two adjacent corners. First, the length of the square is the distance to centre `l`. Then, with corner `c0` at `(0, 0)` and corner `c1` at `(0, l)`, and distances from corners `d_c0` and `d_c1`, then you have `x + y = d_c0` and `x + l-y = d_c1`, which solves to: `2x = d_c0 - d_c1 + l`, `2y = d_c0 + d_c1 - l`. To orient and position the light, you just need to swap x and y, and do `x'=l-x`, `y'=l-y`, and position it. I did this manually by inspection.

## Day 7

09:53/1:45:31

z3 again. didn't realise simple elimination wouldnt work, and thought it was a bug in my code.

Part 1: was enough to assume the first item in each instruction was the result, and recurse through instructions to solve

Part 2: use z3.

## Day 8

04:45/45:30

struggled to build a dp ground up, then realised we don't need dp and just recursion is enough.

Part 1: construct the string as shown

Part 2: All indices in the resulting string must be copied from the original string. Therefore we can define a function `get_start_idx(end_idx)` which maps any index in the resulting string back to its index in the original. If we know which step `end_idx` was added to the string, we can calculate which index it was copied from at that step. On step `x`, the substring starting at index `i = len(s) + x_th triangle number` and length `x` was reversed and appended to the string, so `get_start_idx(end_idx) = i + x - end_idx + x`. Then we recurse until we reach an index in the start.

To get which step we came from, you can precalculate the possible starting indices from each step and linear search. There is a more efficient solution where you compute it online with binary search (but im lazy)

## Day 9
17:57/02:15:37

Wow that was hard (some could say NP-hard), backtracking was too slow which was minorly suprising, i think i needed to run the greedy between guesses, but i thought of the dsu connected components thing before realising this.

Part 1: For each square, maintain a set of possible values. Check its adjacent squares for values that would constraint this square e.g. (`F` above a square would prevent `-`, `F`, `7` because the top of this square must have a connection, and likewise `J` above blocks `|`, `J`, `L` since there has to be no connection). If there is only one possible value, fill it in the grid. Repeat until no more changes.

Part 2: Main new constraint is the single connected component. Maintain the connected components (e.g. DSU). Whenever we are stuck following part 1's algorithm, add an additional check which ensures using a value does not connect 2 already connected components (ie introduces a loop).

## Day 10

13:40/1:34:02

Im so sad I did the a-star and it was really slow so i thought we needed to solve a case by hand, but it was cuz i used sum instead of max in my heuristic...

Part 1: bfs
Part 2: a-star, use part 1 to precompute true distance from every point, and use maximum distance remaining across all cells as heuristic

## Day 11

03:28/02:29:26

Ranges are very sad to debug if you don't get it right the first try. I did try to z3 some constraints, but didn't work.

Part 1: implement the instructions. Can use eval to remove some parsing.
Part 2: Keep track of possible ranges as array of (lower bound, upper bound) that map to the target. Iterate over the list of instructions in reverse, starting with the ranges [[2026, 2026]]. The following description uses inclusive bounds. At each instruction, work out the list of ranges that map to the current ranges after the instruction. For non-conditionals, simply increment/decrement the bounds appropriately (swap lb and ub in X-acc case). For conditionals, work out the ranges that fail the conditional and that pass the conditional. E.g. for `acc = acc + X if acc < Y`, given a range `(lb, ub)`, the fail conditional case (i.e. this instruction is skipped) yields the range `(max(Y, lb), ub)`, since only acc>=Y will skip. In the success conditional case, the previous value must have been `current - X`, which was `< Y`.  Therefore the range is `(lb-x, min(Y-1, ub-x))`. Repeat this analysis for all 4 cases to form a new list of conditionals. We should then merge overlapping ranges and remove invalid ones. Invalid ones are `lb > ub`, and merging can be done by sorting ranges by `ub` and repeatedly merging adjacent ranges greedily.

## Day 12
02:42:24/02:42:28

implementation final day be like

Idea is to only keep track of only edge-to-edge distances at each recursion level for each room.
Assume you have a map per room of `room_d[start_pos] = {end_pos: distance from start to end}` where all starts and ends are at the edge of the room.
For the next level up, we want to dijkstras on the grid to construct the same distance map.
We use coords as nodes, bearing in mind that we need to shift coords in lower levels based on where they are instantiated.
We find the coords of edge squares in the new coord system by taking edges in recursive mode grid and then the corresponding edge in the room map from the level below (aka left edge in recursive grid, so take only left start_pos in `room_d`), and scaling appropriately.
Edges in the graph are then just every path through the current coord in the lower level, which is stored in `room_d`.
Then its just a case of correctly shifting the coords and keeping track of the out-by-ones when moving from one room to the next.
