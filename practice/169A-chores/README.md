# 169A. Chores

**Platform:** Codeforces | **Difficulty:** 800 | **Tags:** sortings
**Link:** https://codeforces.com/problemset/problem/169/A

## Problem

There are `n` chores, each with complexity `h[i]`. Pick an integer threshold `x`:

- Petya gets every chore with complexity **greater than** `x`.
- Vasya gets every chore with complexity **less than or equal to** `x`.

Petya must get exactly `a` chores and Vasya exactly `b`, where `a + b = n`.
Count the valid integer values of `x`.

**Input:** `n a b` on the first line, then `n` values of `h`.
`2 ≤ n ≤ 2000`, `a, b ≥ 1`, `1 ≤ h[i] ≤ 10^9`. Values may repeat.

**Output:** the number of valid `x` (`0` if none).

## Examples

| Input | Output |
|---|---|
| `5 2 3` / `6 2 3 100 1` | `3` |
| `7 3 4` / `1 1 9 1 1 1 1` | `0` |

## Idea

Sort the complexities. Vasya must get the `b` smallest chores, so `x` has to:

- include the `b`-th chore: `x >= h[b-1]` (0-indexed)
- exclude the next one: `x < h[b]`

So `h[b-1] <= x < h[b]`, and the number of integers in that range is:

**answer = h[b] - h[b-1]**

If the two values are equal, the answer is `0` automatically.

## Dry run (Example 1)

Sorted: `1 2 3 6 100`, `b = 3`

- `h[b-1] = h[2] = 3`
- `h[b] = h[3] = 6`
- Answer: `6 - 3 = 3` (x = 3, 4, 5)

## Solution (Python)

```python
n, a, b = map(int, input().split())
h = sorted(map(int, input().split()))
print(h[b] - h[b - 1])
```

## Solution (C++)

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, a, b;
    cin >> n >> a >> b;
    vector<int> h(n);
    for (int &v : h) cin >> v;
    sort(h.begin(), h.end());
    cout << h[b] - h[b - 1] << endl;
}
```

## Complexity

- **Time:** O(n log n), for sorting
- **Space:** O(n)

## Takeaway

When a threshold splits items into two groups, sort first and look at the gap at the boundary.

## Common mistake

Using `h[a] - h[a-1]`. The boundary is after **Vasya's** `b` chores, not Petya's `a`.
