# Codeforces 263A - Beautiful Matrix

**Time limit per test:** 2 seconds
**Memory limit per test:** 256 megabytes

## Problem

You've got a 5 × 5 matrix, consisting of 24 zeroes and a single number one. Let's index the matrix rows by numbers from 1 to 5 from top to bottom, let's index the matrix columns by numbers from 1 to 5 from left to right. In one move, you are allowed to apply one of the two following transformations to the matrix:

1. Swap two neighboring matrix rows, that is, rows with indexes `i` and `i + 1` for some integer `i` (1 ≤ i < 5).
2. Swap two neighboring matrix columns, that is, columns with indexes `j` and `j + 1` for some integer `j` (1 ≤ j < 5).

You think that a matrix looks beautiful, if the single number one of the matrix is located in its middle (in the cell that is on the intersection of the third row and the third column). Count the minimum number of moves needed to make the matrix beautiful.

## Input

The input consists of five lines, each line contains five integers: the j-th integer in the i-th line of the input represents the element of the matrix that is located on the intersection of the i-th row and the j-th column. It is guaranteed that the matrix consists of 24 zeroes and a single number one.

## Output

Print a single integer — the minimum number of moves needed to make the matrix beautiful.

## Examples

### Example 1

Input:

```
0 0 0 0 0
0 0 0 0 1
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
```

Output:

```
3
```

The `1` is at 0-based `(1, 4)`, so the answer is `|1 - 2| + |4 - 2| = 3`.

### Example 2

Input:

```
0 0 0 0 0
0 0 0 0 0
0 1 0 0 0
0 0 0 0 0
0 0 0 0 0
```

Output:

```
1
```

The `1` is at 0-based `(2, 1)`, so the answer is `|2 - 2| + |1 - 2| = 1`.

## Approach

1. Read the 5x5 matrix.
2. Find the position `(row, column)` of the `1`.
3. The center is at index `(2, 2)` with 0-based indexing.
4. Each adjacent row swap moves the `1` by one row, and each adjacent column swap moves it by one column. So the minimum number of moves is the **Manhattan distance** from the `1` to the center:

```
answer = |row - 2| + |col - 2|
```

## Solution

```python
# Read the 5x5 matrix, one row per line
matrix = []
for i in range(5):
    row = list(map(int, input().split()))
    matrix.append(row)

# Find the position (row, column) of the single 1
location_1 = []
for i in range(5):
    for j in range(5):
        if matrix[i][j] == 1:
            location_1 = [i, j]

# The center of a 5x5 matrix is at index (2, 2) with 0-based indexing
middle_x = 2
middle_y = 2

# Each adjacent row swap moves the 1 by one row, and each adjacent column
# swap moves it by one column, so the minimum number of moves is the
# Manhattan distance from the 1 to the center
ans = abs(location_1[0] - middle_x) + abs(location_1[1] - middle_y)
print(ans)
```

## Complexity

- Time: O(1), since the matrix is always 5x5 (25 cells).
- Space: O(1).

## Common Mistakes

- Using `(3, 3)` as the center. With 0-based indexing it is `(2, 2)`.
- Using a tuple like `([], [], [], [], [])` for the matrix. Tuples cannot be assigned to, so use a list.
- Writing `matrix[i[j]]` instead of `matrix[i][j]`.
