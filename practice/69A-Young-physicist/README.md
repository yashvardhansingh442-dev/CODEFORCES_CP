# 69A. Young Physicist

**Platform:** Codeforces | **Time limit:** 2 seconds | **Memory limit:** 256 MB | **Pattern:** Implementation / Simulation

## Problem Statement

A guy named Vasya attends the final grade of a high school. One day Vasya decided to watch a match of his favorite hockey team. And, as the boy loves hockey very much, even more than physics, he forgot to do the homework. Specifically, he forgot to complete his physics tasks. Next day the teacher got very angry at Vasya and decided to teach him a lesson. He gave the lazy student a seemingly easy task: You are given an idle body in space and the forces that affect it. The body can be considered as a material point with coordinates (0; 0; 0). Vasya had only to answer whether it is in equilibrium. "Piece of cake" — thought Vasya, we need only to check if the sum of all vectors is equal to 0. So, Vasya began to solve the problem. But later it turned out that there can be lots and lots of these forces, and Vasya can not cope without your help. Help him. Write a program that determines whether a body is idle or is moving by the given vectors of forces.

### Input

The first line contains a positive integer `n` (1 ≤ n ≤ 100), then follow `n` lines containing three integers each: the `xi` coordinate, the `yi` coordinate and the `zi` coordinate of the force vector, applied to the body (-100 ≤ xi, yi, zi ≤ 100).

### Output

Print the word `YES` if the body is in equilibrium, or the word `NO` if it is not.

### Examples

**Input**
```
3
4 1 7
-2 4 -1
1 -5 -3
```
**Output**
```
NO
```

**Input**
```
3
3 -1 7
-5 2 -4
2 -1 -3
```
**Output**
```
YES
```

---

## Problem Understanding

A body is in equilibrium when the net force on it is zero. Given `n` force vectors in 3D, we must check whether their vector sum is `(0, 0, 0)`.

## Approach

Add all x-components, all y-components and all z-components separately. If all three totals are `0`, the body is in equilibrium. Otherwise it is not.

## Algorithm

1. Read `n`.
2. Initialize `sx = sy = sz = 0`.
3. For each of the `n` vectors, add its components to `sx`, `sy`, `sz`.
4. If `sx == sy == sz == 0`, print `YES`; else print `NO`.

## Code

```python
n = int(input())
sx = sy = sz = 0

for _ in range(n):
    x, y, z = map(int, input().split())
    sx += x
    sy += y
    sz += z

print("YES" if sx == 0 and sy == 0 and sz == 0 else "NO")
```

## Line-by-Line Explanation

- `n = int(input())`: Reads the number of forces.
- `sx = sy = sz = 0`: Running totals for the x, y and z components.
- `for _ in range(n):`: Loops once per force vector.
- `x, y, z = map(int, input().split())`: Parses one line into three integers.
- `sx += x` / `sy += y` / `sz += z`: Accumulates each component independently.
- `print("YES" if ... else "NO")`: Equilibrium only if all three sums are zero.

## Dry Run

Input (Example 1): `(4, 1, 7)`, `(-2, 4, -1)`, `(1, -5, -3)`

| Step | Vector | sx | sy | sz |
|------|--------|----|----|----|
| Start | - | 0 | 0 | 0 |
| 1 | (4, 1, 7) | 4 | 1 | 7 |
| 2 | (-2, 4, -1) | 2 | 5 | 6 |
| 3 | (1, -5, -3) | 3 | 0 | 3 |

Final sum is `(3, 0, 3)`, which is not zero, so the answer is `NO`.

Example 2: `(3,-1,7) + (-5,2,-4) + (2,-1,-3) = (0, 0, 0)`, so the answer is `YES`.

## Complexity

- Time: `O(n)`, one pass over the vectors.
- Space: `O(1)`, only three running sums.

## Edge Cases

- `n = 1`: Equilibrium only if the single vector is `(0, 0, 0)`.
- Cancelling components in one axis but not another (e.g. `(1,0,0)` and `(-1,1,0)`): Each axis is checked separately, so this gives `NO`.
- Negative values: Handled naturally by integer addition.
- Large sums: Max magnitude is 100 × 100 = 10,000, no overflow concerns.
