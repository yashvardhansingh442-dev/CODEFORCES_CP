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
