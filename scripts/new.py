"""Scaffold a solution folder (solution.py + README.md).

Usage:
  python scripts/new.py practice 1850B ten-words-of-wisdom 800
  python scripts/new.py contest 2026/2150-div2 A
"""
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
tpl = (root / "templates" / "template.py").read_text()
readme_tpl = (root / "templates" / "problem_README.md").read_text()

if len(sys.argv) < 4:
    sys.exit(__doc__)

mode = sys.argv[1]
if mode == "practice":
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    pid, name, rating = sys.argv[2], sys.argv[3], sys.argv[4]
    folder = root / "practice" / rating / f"{pid}-{name}"
    digits = "".join(c for c in pid if c.isdigit())
    letter = pid[len(digits):]
    url = f"https://codeforces.com/problemset/problem/{digits}/{letter}"
    out = folder / "solution.py"
    readme = readme_tpl.format(pid=pid, name=name.replace("-", " ").title(), rating=rating, url=url)
else:
    contest, idx = sys.argv[2], sys.argv[3]
    out = root / "contests" / contest / f"{idx}.py"
    readme = None

if out.exists():
    sys.exit(f"{out} already exists")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(tpl)
if readme:
    (out.parent / "README.md").write_text(readme)
print(f"created {out}")
