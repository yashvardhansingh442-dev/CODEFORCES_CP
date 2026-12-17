A. Chores
Problem summary
Petya and Vasya must divide n chores between them.

Each chore has an integer complexity h[i]. They want to choose an
integer threshold x such that:
- Petya receives exactly a chores whose complexity is greater
  than x.
- Vasya receives exactly b chores whose complexity is less than or
  equal to x.
- a + b = n.
Your task is to count how many integer values of x make this division
possible.
Input
- The first line contains three integers: n, a, and b.
- The second line contains n integers representing the chore
  complexities.
Constraints:
- 2 <= n <= 2000
- a >= 1, b >= 1, and a + b = n
- 1 <= h[i] <= 10^9
- The complexity values are not necessarily distinct.
Output
Print the number of valid integer thresholds x.
Example
Suppose the input is:
5 2 3
6 2 3 100 1
After sorting, the complexities are:
1 2 3 6 100
Vasya must receive the three smallest chores, while Petya receives the
remaining two. Thus, x can be 3, 4, or 5, giving an answer of:
3
Key observation
After sorting the complexities, let:
- L be the b-th smallest value.
- R be the next value, at position b + 1.
A valid threshold must satisfy:
L <= x < R
Therefore, the answer is:
R - L
If R equals L, there are no valid thresholds.
Python solution
n, a, b = map(int, input().split())
h = list(map(int, input().split()))

h.sort()

print(h[b] - h[b - 1])
Complexity analysis
- Time complexity: O(n log n) because of sorting.
- Auxiliary space: O(n) for storing the input array.
