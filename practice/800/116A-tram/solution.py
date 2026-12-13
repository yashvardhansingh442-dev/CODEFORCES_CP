n = int(input())
cur = best = 0
for _ in range(n):
    a, b = map(int, input().split())
    cur += b - a
    best = max(best, cur)
print(best)
