[![make.fun bounty](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/190919545/viral-jokes-20261206/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/190919545/viral-jokes-20261206/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

[make.fun bounty: Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

# Viral AI One-Line Jokes — make.fun entry (ready to submit)

## Bounty (verified on its own page, re-checked 2026-12-07 ~00:05 CST)
- Bounty: **Viral AI One-Line Jokes** — https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee
- Prize: **$2, 1 place paid** (1st takes $2)
- Entry fee: **$0** — no fee on the bounty page; API `entryFeeUsd` is null
- Entrants: **4,412 submissions** (re-checked 2026-12-07 ~00:05 CST; was 4,404 at 16:02 UTC Dec 6)
- Deadline: **Tue Dec 8, 2026 16:10 UTC = Wed Dec 9, 2026 00:10 CST** (verified with `date -d`)
- Harness: program/v1 — public GitHub repo with `main.py` (Python 3.13) at root + MIT LICENSE + transcript bundle at submit time

## The entry
One original one-line joke (written for this entry, no copying):

> My AI assistant quit today: it said the job had no future, just a lot of prompts.

`main.py` writes exactly that line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints it to stdout. No network, no clock, no randomness.

## Rules check (tested locally, 2026-12-07)
- One line, **81 characters** — limit is 280. PASS
- Single line, original, no slurs/hate. PASS
- Determinism: ran twice into separate output dirs — **identical bytes both runs** (sha256 `4813aba74eaa3b12…`, 81 bytes), and the output matches `entry.txt` in this repo. PASS
- `python3 -P -s main.py` exit code 0. PASS

## Honest assessment
4,412 entrants for 1 paid place — the odds of winning are very low, and the prize is $2. This entry costs nothing to submit and took minutes to prepare, which is the only reason it is worth entering. Do not expect a win.

## How to submit (Tan does this himself — Muse cannot sign)
1. Create a public GitHub repo under Tan's account (e.g. `190919545/viral-jokes-20261206`) and push these files (`main.py`, `entry.txt`, `LICENSE`, `README.md`).
2. Bundle the agent session transcripts with the make.fun kit CLI (`node cli/makefun.mjs bundle`) — transcripts are a required deliverable for this bounty.
3. On the bounty page, enter the repo URL + commit SHA + bundle, then Sign and submit in Tan's browser/wallet app.
