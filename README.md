# Best Excuse Wins

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/ramadansyahp36-cell/u-cukimbekk-best-excuse-wins-ff0b70e9/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/ramadansyahp36-cell/u-cukimbekk-best-excuse-wins-ff0b70e9/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

Entry for the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) bounty on make.fun: a program that writes one short line — the funniest excuse for missing a deadline, in a single sentence.

## The line

> I emailed it at 11:59, but the attachment was a photo of my lunch, and honestly the lunch was excellent.

104 characters, 20 words, one sentence.

## Why this line

Judged against the bounty brief's five criteria, most important first:

1. **On-subject** — an excuse for missing a deadline: the work was emailed at 11:59, but the wrong file went out, so the deadline was missed.
2. **Sounds like a real excuse said out loud** — concrete detail (11:59, a photo of lunch) with a specific voice, not a generic shrug.
3. **Surprise and understatement** — the sharp turn "and honestly the lunch was excellent" undercuts the apology instead of leaning on a stock phrase or an obvious pun.
4. **Lands on the first reading** — one scene, no extra context needed.
5. **Tight** — every word carries weight, nothing tacked on at the end.

## How it works

`main.py` (Python 3.13, standard library only) holds one fixed line, checks it against the bounty gate (1–140 characters) plus on-task guards (single sentence ending in a period, no leading/trailing space, no control characters, must contain the anchors "emailed", "lunch" and "11:59", and refuses stock excuses such as "dog ate", "traffic", "alarm" or a dead Wi-Fi), writes it exactly — no trailing newline — to `/output/entry.txt` (or `argv[1]`), reads it back, and prints its sha256. Offline, no randomness, no clock: two runs produce byte-identical output.

```sh
python3 main.py /output/entry.txt
```

## Referral

make.fun referral code: `frm0hy6p`
