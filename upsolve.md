# Upsolve log

Problems where my first idea was wrong, I got stuck, or I needed help. Clean solves live in `practice/`, not here.

**Outcome key:** `alone` = solved myself (but the first idea needed fixing) · `hint` = needed a nudge · `editorial` = read the solution · `late` = solved after the contest ended · `retry` = failed the one-week re-attempt

| Date | Problem | Rating | Tags | Outcome | Fix / idea | Re-attempt |
| ------ | --------- | -------- | ------ | --------- | ------------ | ------------ |
| 2026-10-11 | [4A - Watermelon](https://codeforces.com/problemset/problem/4/A) | 800 | math, brute force | alone | Answer is YES only if `w > 2` and `w % 2 == 0` | NA |
| 2026-10-11 | [71A - Way Too Long Words](https://codeforces.com/problemset/problem/71/A) | 800 | strings, implementation | editorial | If `len(word) > 10`: `word[0] + str(len(word) - 2) + word[-1]`, else print as is | NA |
| 2026-10-12 | [231A - Team](https://codeforces.com/problemset/problem/231/A) | 800 | greedy, brute force, implementation | alone | For each problem, read the 3 values and count it if their sum is >= 2 | NA |
| 2026-10-13 | [50A - Domino piling](https://codeforces.com/problemset/problem/50/A) | 800 | math, greedy | alone | Each domino covers 2 cells, so the answer is `(M * N) // 2` | 2026-10-20 |
| 2026-10-13 | [158A - Next Round](https://codeforces.com/problemset/problem/158/A) | 800 | implementation | alone | Count scores `>= a[k-1]` and `> 0` (a zero score never advances) | 2026-10-20 |
| 2026-10-14 | [236A - Boy or Girl](https://codeforces.com/problemset/problem/236/A) | 800 | brute force, implementation, strings | alone | Count distinct characters with `len(set(s))`: even → `CHAT WITH HER!`, odd → `IGNORE HIM!` | NA |
| 2026-10-16 | [339A - Helpful Maths](https://codeforces.com/problemset/problem/339/A) | 800 | implementation, sortings, strings | alone | `s.split('+')`, sort the numbers, join back with `'+'` | 2026-10-23 |
| 2026-10-17 | [112A - Petya and Strings](https://codeforces.com/problemset/problem/112/A) | 800 | implementation, strings | alone | Lowercase both strings, compare, print -1 / 0 / 1 | NA |
| 2026-10-18 | [266A - Stones on the Table](https://codeforces.com/problemset/problem/266/A) | 800 | implementation | alone | Count adjacent equal pairs `s[i] == s[i+1]` | NA |
| 2026-10-21 | [266B - Queue at the School](https://codeforces.com/problemset/problem/266/B) | 800 | implementation, constructive algorithms | alone | Simulate `t` seconds, swapping each `BG` to `GB` in one left-to-right pass (skip past a swapped pair so a boy moves only once per second) | NA |
| 2026-10-27 | [110A - Nearly Lucky Number](https://codeforces.com/problemset/problem/110/A) | 800 | implementation | alone | Count the digits `4` and `7`; print YES if that count is 4 or 7 | 2026-11-03 |
| 2026-11-13 | [469A - I Wanna Be the Guy](https://codeforces.com/problemset/problem/469/A) | 800 | implementation | alone | Take the union of both level sets and compare its size to `n`, so shared levels count once | 2026-12-20 |
| 2026-11-14 | [281A - Word Capitalization](https://codeforces.com/problemset/problem/281/A) | 800 | implementation, strings | alone | `s[0].upper() + s[1:]`. Not `capitalize()`, which lowercases the rest | NA |
| 2026-12-10 | [116A - Tram](https://codeforces.com/problemset/problem/116/A) | 800 | implementation | alone | Running total of `cur += b - a` (exit minus enter); answer is the max `cur` seen | NA |
| 2026-12-12 | [69A - Young Physicist](https://codeforces.com/problemset/problem/69/A) | 800 | implementation, math, physics | alone | Sum x, y and z separately; YES only if all three sums are 0 | 2026-12-19 |
| 2026-12-13 | [263A - Beautiful Matrix](https://codeforces.com/problemset/problem/263/A) | 800 | implementation | alone | Find the `1`, answer is its Manhattan distance to the centre `(2, 2)` | NA |

## Recurring weak spots

Update this every ~10 rows by scanning the table for recurring mistakes.

- Edge cases at the smallest inputs (4A: `w = 2`). Check minimum values before submitting.
- Getting started on string problems without a tutorial (71A). Practice slicing and indexing (`s[0]`, `s[-1]`, `len(s)`).
- First-submit failures that weren't logic: compilation errors on 236A and 69A, and a wrong answer on 469A (test 12). Run every sample locally before submitting, and re-read the input format.
- Overdue re-attempts: 50A, 158A, 339A and 110A have re-attempt dates in the past and no result yet. Do them and fill in the column.

## Habits

- Upsolve within 1-2 days of the contest.
- Re-attempt a week later without looking at notes. If it fails, mark `retry` instead of closing the row.
- Keep table cells to one line. Longer write-ups go in `practice/` or `topics/` and get linked here.
