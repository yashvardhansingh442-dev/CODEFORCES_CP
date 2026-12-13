<div align="center">

# ⚔️ CODEFORCES_CP

**My competitive programming journey on Codeforces — written in Python, one problem at a time.**

[![Codeforces](https://img.shields.io/badge/Codeforces-yashvardhansingh442-1F8ACB?style=for-the-badge&logo=codeforces&logoColor=white)](https://codeforces.com/profile/yashvardhansingh442)
[![Language](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Grinding-success?style=for-the-badge)](#-roadmap)

</div>

---

## 📖 About

This repo is my public log of competitive programming. Every accepted solution lives here with its **key idea written down**, and every problem where my first attempt failed or I needed help goes into [`upsolve.md`](upsolve.md) with the fix and a one-week re-attempt date.

The goal isn't just a rating number. It's building the problem-solving speed and pattern recognition that carry over into everything else I build (algorithms, systems, robotics/AI work).

Companion repo: [LEETCODE_DSA](https://github.com/yashvardhansingh442-dev/LEETCODE_DSA) — structured DSA practice that feeds into this one.

## 📊 Stats

| | |
|---|---|
| **Handle** | [yashvardhansingh442](https://codeforces.com/profile/yashvardhansingh442) |
| **Current rating** | Unrated (just getting started) |
| **Language** | Python 3 (switch to **PyPy 3** when a problem hits the time limit) |
| **Started** | October 2026 |

<!-- STATS:START -->
| Rating | Solved |
|--------|--------|
| 800 | 16 |
| **Total** | **16** |
<!-- STATS:END -->

> Refresh with `python scripts/stats.py yashvardhansingh442` (needs internet; it rewrites the table above).

## 🗂️ Repository Structure

```
CODEFORCES_CP/
├── templates/                 # template.py (fast IO) + problem_README.md
├── practice/
│   └── <rating>/<id>-<name>/  # solution.py + README.md, grouped by rating
├── contests/
│   └── <year>/<round>/        # Live contest solutions (A.py, B.py, ...)
├── topics/                    # Pattern notes (dp, graphs, ...)
├── scripts/
│   ├── new.py                 # Scaffold a new solution folder
│   └── stats.py               # Refresh the stats table
├── upsolve.md                 # Problems that needed a fix, hint or editorial
└── README.md
```

## ⚡ Workflow

Every problem goes through the same loop:

1. **Scaffold** the folder:
   ```bash
   python scripts/new.py practice 1850B ten-words-of-wisdom 800
   ```
   For a live round: `python scripts/new.py contest 2026/2150-div2 A`
2. **Solve** it. Make a real attempt before reading any editorial.
3. **Test the samples locally** before submitting, so silly errors don't cost a submission:
   ```bash
   python practice/800/1850B-ten-words-of-wisdom/solution.py < sample.txt
   ```
4. **Submit** on Codeforces (Python 3, or PyPy 3 if it's slow).
5. **Record it:**
   - **Accepted first try** → fill in the header and the problem `README.md` (idea, complexity), then commit.
   - **Anything else** (WA, CE, TLE, got stuck, used a hint or editorial) → commit once Accepted, and add a row to [`upsolve.md`](upsolve.md).
6. **Re-attempt** logged problems a week later without notes, and fill in the *Re-attempt* column.
7. **Write the topic note.** After 3+ problems of one pattern, add a note in `topics/` and update the tracker below.
8. **Refresh stats** now and then with `scripts/stats.py`.

## 🧩 Solution File Format

`templates/template.py` gives every new solution this header and a fast-IO skeleton:

```python
"""
Problem : 1850B - Ten Words of Wisdom
Rating  : 800
Tags    : implementation, sortings
Idea    : Filter by a_i <= 10, then pick the one with max b_i.
Verdict : Accepted (Python 3)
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
```

Problems without a test-case count (single-input problems) can drop `main()` and read input directly. The first 16 solutions predate the template, so they have no header yet; their ideas are in each problem's `README.md` and in `upsolve.md`.

## 🧠 Topics Tracker

| Topic | Status | Notes |
|-------|--------|-------|
| Implementation / Brute force | 🟡 In progress | Most of the 16 solves so far |
| Strings | 🟡 In progress | 71A, 112A, 236A, 281A, 339A |
| Math / Number theory | 🟡 Starting | 4A, 50A |
| Greedy | ⚪ Not started | |
| Sorting & Binary search | ⚪ Not started | |
| Prefix sums / Two pointers | ⚪ Not started | |
| Constructive algorithms | ⚪ Not started | |
| Graphs (BFS / DFS / DSU) | ⚪ Not started | |
| Dynamic programming | ⚪ Not started | |
| Data structures (heaps, segment tree) | ⚪ Not started | |

## 🎯 Roadmap

- [ ] Complete the first rated contest and get an initial rating
- [ ] Solve 100 problems rated 800–1000 (16 / 100)
- [ ] Reach **Pupil** (1200+)
- [ ] Reach **Specialist** (1400+)
- [ ] Reach **Expert** (1600+)
- [ ] Write up notes for every core topic in `topics/`

## 📝 Principles

- **Upsolve everything.** A failed problem is only wasted if I don't learn the missing idea.
- **Idea first, code second.** Every commit explains *why* the solution works.
- **Run the samples before submitting.**
- **Consistency over intensity.** A little every day beats a weekend binge.
- **Read editorials only after a real attempt.**

## 🔗 Links

- Codeforces: [yashvardhansingh442](https://codeforces.com/profile/yashvardhansingh442)
- LeetCode: [Yash04_09](https://leetcode.com/u/Yash04_09/)
- GitHub: [yashvardhansingh442-dev](https://github.com/yashvardhansingh442-dev)

---

<div align="center">

*Solve. Fail. Upsolve. Repeat.*

</div>
