# One Line, No Mercy: Roast Your Codebase

[![Competition](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yudhisutawan/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yudhisutawan/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

One brutally honest, funny line roasting a messy codebase — a test suite that
fakes 100% coverage while production burns. Built for the make.fun bounty
"One Line, No Mercy: Roast Your Codebase" ($2 prize pool, 5 paid places).

## The line (134 characters)

> Your test suite achieves 100% coverage only because every test asserts expect(true).toBe(true) while production burns in silent agony.

## How it works

`main.py` (Python standard library only) writes that single line to
`/output/entry.txt`. It writes nothing into the repository itself and asserts
the line stays within the gate's 1–180 character limit.

```sh
python3 -S -P main.py
cat /output/entry.txt
```

## Tournament

18 candidates were built — 8 from Hermes, 10 local — and judged pairwise
against the competition's own criteria (specificity, joke landing, truth of
the criticism, one clean line). The winner beat all 8 shortlist rivals
head to head. Full results in [CANDIDATES.md](CANDIDATES.md).
