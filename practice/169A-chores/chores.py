n, a, b = map(int, input().split())
h = list(map(int, input().split()))

h.sort()

left = h[b - 1]
right = h[b]

print(right - left)
