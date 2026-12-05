# The Excuse You Blurt Out After Wiping Production

[![make.fun · u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/m1651/makefun-wiped-prod-excuse/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/m1651/makefun-wiped-prod-excuse/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

## What it does

This entry writes a single 82-character line to `/output/entry.txt`: the
panicked excuse a developer blurts in the first second after dropping the
production database — "Nobody panic, the backup is safe" — followed by the
twist that the backup was stored inside the very database just dropped.
The joke is complete within the line itself: a genuine first-second blurt,
specific developer texture, and a surprise turn on the one safety net.

## How to run

```sh
python3 main.py
```

This writes `/output/entry.txt`. Before writing, the program checks its
own line against the competition gate (exactly one line, 1–140 characters,
not only whitespace) and aborts with an error instead of producing an
invalid file.
