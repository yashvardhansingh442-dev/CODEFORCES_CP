"""
Problem : <id> - <name>
Rating  : <rating>
Tags    : <tag1>, <tag2>
Idea    : <one line: the key insight>
Verdict : Accepted (PyPy 3)
"""
import sys
input = sys.stdin.readline


def ints():
    return list(map(int, input().split()))


def solve():
    pass


def main():
    t = int(input())
    for _ in range(t):
        solve()


main()
