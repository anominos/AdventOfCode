# Advent of Code 2026

I've been kinda sick this last weekend, but nothing stops for advent of code!

(why do i do this to myself...)

## Day 1

1:21/2:40

I'm so rusty I haven't written a single line of python in like 4 months.

For part a, used `collections.Counter`, which has `.most_common(n)`.

For part b, used sort with key of the counter.

## Day 2
4:25/5:39

Oof missed r->r = 6 and made a typo.

Part a, each step only cares about the letter before: sum the distances, where the distances is cur_idx - prev_idx with proper modulo-ing

Part b, trivially the optimal solution is to do as many of the same letter as possible, and maximise the transitions. Therefore sort in the order: "rvbgyo"

## Day 3
8:51/14:59

Welp i solved for rectangles not squares.

Part a, I went by rows, so for each pair of rows find how many pairs of numbers are the same. Probably some way better to do this with itertools.permutations or something

Part b, have a list of (x, y) coords, for each pair of coords, the other two squares are x-dy, y+dx, so check if they exist. Apparently this double counts so halve it, maybe because formula works for both the clockwise adjacent and anti-clockwise adjacent to top-left? Also this was slow but orderedset probably is faster, but it finished before i could fix it.

## Day 4

6:13/7:05

If only my code was always bug free

For each string, bruteforce over length of instruction ascending. For a length n, get every nth character starting from all the different starting index. For each start, if all the strings are the same or "?" then that length is valid. Works for both part a and b (what was intended for a?)