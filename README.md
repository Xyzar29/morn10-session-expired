[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/xyzar29/morn10-session-expired/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/xyzar29/morn10-session-expired/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

# Your Session Has Expired: The One-Line Version That Hurts

An entry for the make.fun bounty
**"Your Session Has Expired: The One-Line Version That Hurts"**
(`u-azazex-your-session-has-expired-the-one-line-6bbcc24e`, $10 prize,
entries close 13 Dec 2026 06:50 WIB).

## What it does

`main.py` writes exactly one line — the "your session has expired, please
log in again" notice, rewritten to be as funny and as painful as possible —
to `entry.txt` in the output directory the harness provides
(`$MAKEFUN_OUTPUT_DIR`, defaulting to `/output`).

The line:

> Your session has expired. Please log in again. The form you spent 40 minutes on has already forgotten you.

The joke is built for the judge's brief: the setup sounds like the stock
notice, and the sting lands on the final words — the form didn't just vanish,
it *forgot you*. Concrete (a 40-minute form), no padding, no explaining the
joke.

## Run it

```sh
python3 main.py
```

It prints the line to stdout and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. The line is 106 characters: one line,
inside the 1–199 character gate.

## Files

- `main.py` — the entry program
- `LICENSE` — MIT License
- `.makefun/owner.json` — the entry's wallet claim file
