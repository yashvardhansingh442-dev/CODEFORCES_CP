# A. Blackjack

## Problem
You play with a standard 52-card deck and already hold the **queen of spades** (10 points). Count the ways to pick a second card so that the total is exactly `n` (1 ≤ n ≤ 25).

Card values: 2–10 are worth their number, J/Q/K are worth 10, and an ace is worth 1 or 11.

## Approach
Let `need = n - 10`.

| need | Ways | Reason |
|---|---|---|
| 10 | 15 | 16 ten-point cards, minus the queen of spades |
| 1–9 or 11 | 4 | One card per suit (1 and 11 are aces) |
| anything else | 0 | No such card |

## Solution (Python)
```python
need = int(input()) - 10

if need == 10:
    print(15)
elif 1 <= need <= 9 or need == 11:
    print(4)
else:
    print(0)
```

## Examples
| Input | Output |
|---|---|
| 12 | 4 |
| 20 | 15 |
| 10 | 0 |

## Complexity
Time: O(1). Space: O(1).
