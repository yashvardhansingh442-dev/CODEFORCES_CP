# 116A. Tram

**Platform:** Codeforces
**Time limit:** 2 seconds
**Memory limit:** 256 megabytes

## Problem Statement

Linear Kingdom has exactly one tram line. It has `n` stops, numbered from 1 to `n` in the order of the tram's movement. At the i-th stop, `a_i` passengers exit the tram, while `b_i` passengers enter it. The tram is empty before it arrives at the first stop. Also, when the tram arrives at the last stop, all passengers exit so that it becomes empty.

Your task is to calculate the tram's minimum capacity such that the number of people inside the tram at any time never exceeds this capacity. Note that at each stop all exiting passengers exit before any entering passenger enters the tram.

## Input

The first line contains a single number `n` (2 ≤ n ≤ 1000), the number of the tram's stops.

Then `n` lines follow, each containing two integers `a_i` and `b_i` (0 ≤ a_i, b_i ≤ 1000): the number of passengers that exit the tram at the i-th stop, and the number of passengers that enter the tram at the i-th stop. The stops are given from the first to the last stop in the order of the tram's movement.

Guarantees:

- The number of people who exit at a given stop does not exceed the total number of people in the tram immediately before it arrives at the stop. In particular, `a_1 = 0`.
- At the last stop, all the passengers exit the tram and it becomes empty.
- No passenger enters the tram at the last stop, i.e. `b_n = 0`.

## Output

Print a single integer denoting the minimum possible capacity of the tram (0 is allowed).

## Example

**Input**
```
4
0 3
2 5
4 2
4 0
```

**Output**
```
6
```

## Note

For the first example, a capacity of 6 is sufficient:

- At the first stop, the tram is empty before arriving. Then 3 passengers enter, so there are 3 inside.
- At the second stop, 2 passengers exit (1 remains). Then 5 enter, so there are 6 inside.
- At the third stop, 4 passengers exit (2 remain). Then 2 enter, so there are 4 inside.
- At the last stop, all remaining passengers exit, leaving the tram empty, which matches the constraints.

The number of passengers never exceeds 6, so a capacity of 6 is sufficient. It is also not possible for the tram to have a capacity less than 6, so 6 is the answer.

---

## Solution

### Approach

Simulate the ride. After each stop, update the current load with `cur += b - a`, and keep track of the maximum value seen. Since exits happen before entries at each stop, the load right after boarding is the peak for that stop, so checking only after each stop is enough.

### Code (Python)

```python
n = int(input())
cur = best = 0
for _ in range(n):
    a, b = map(int, input().split())
    cur += b - a
    best = max(best, cur)
print(best)
```

### Complexity

- **Time:** O(n)
- **Space:** O(1)

### Trace on the sample

| Stop | a | b | Load after stop |
|------|---|---|-----------------|
| 1 | 0 | 3 | 3 |
| 2 | 2 | 5 | 6 |
| 3 | 4 | 2 | 4 |
| 4 | 4 | 0 | 0 |

Maximum load = **6**.
