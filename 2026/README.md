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
