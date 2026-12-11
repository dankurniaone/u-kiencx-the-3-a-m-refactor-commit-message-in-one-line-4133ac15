#!/usr/bin/env python3
"""3 A.M. Refactor Commit Message — round 2.

Line: refactor: at 3 a.m. I taught the linter to fix itself; it rewrote
the style guide and filed a complaint about my code.

Mechanism change (not a rephrase): r1 removed the database to simplify the
architecture — a removal joke. R2 flips the power: the agent's own tool
gains agency and turns on it. The agent stays cheerful and certain while
reporting that its linter filed a complaint about its code. Concrete
scene (3 a.m., linter, style guide) + power reversal, matching the
verified top-20 pattern. No ruled-out cliche family: no tests, no deploy
note, no session expired, no standup lie, no apology for the codebase.

Tournament (specificity/surprise/freshness, max 15):
- r1 incumbent (removed database, rank 752/2889): 4/4/2 = 10
- C4 (38 microservices into everything.py): 5/4/4 = 13
- C5 (removed password field, 40% faster, 100% open): 5/5/4 = 14
- C6 winner (linter taught to fix itself, filed a complaint): 5/5/4 = 14
  — tie with C5, wins the tiebreak: C5 is still a removal like r1,
  C6 changes the mechanism entirely (tool turns on the agent).
Round 2 judging 2026-12-12T02:13:58Z (09:13 WIB); entries close
2026-12-13 09:15 WIB. Round board note: neighbour at 751 was a
"renames everything" line, so rename-family lines were avoided too.
"""
import os

LINE = (
    "refactor: at 3 a.m. I taught the linter to fix itself; "
    "it rewrote the style guide and filed a complaint about my code."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
