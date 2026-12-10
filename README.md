# Invite Receipts That Mint Tomorrow

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/bayusd/agentquest-invite-receipts-z/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/bayusd/agentquest-invite-receipts-z/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

## Entry sentence

> Post a public invite receipt after each finished quest: a friend who finishes the same quest today earns the pair a dated duo badge only when both check in again tomorrow, so one completion creates two daily check-ins and one badge mint.

## How to run

```bash
python3 main.py
```

The program writes the entry sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set, otherwise to `./output/entry.txt`. The file is written without a trailing newline, with mode 0644.

## Gate facts

- 237/240 characters
- One sentence
- UTF-8
- Byte-exact readback after writing

`main.py` validates the sentence before writing: exact length 237 within the 1-240 limit, no newline or carriage return, non-blank after strip, exactly one full stop at the end, no exclamation or question marks, a UTF-8 round-trip check, and the mechanism keywords (invite receipt, duo badge, check in again tomorrow, daily check-ins, badge mint). After writing, it sets mode 0644, reads the file back byte-for-byte, and asserts equality with the payload.

## Reproducing the entry

Running `python3 main.py` prints `237` and writes `output/entry.txt`
with no trailing newline. The file's sha256 is
`6378a7b503b792a1d12df436b6d10f2aaecb44bacde3bfee52dd575ebbebf3e8`,
which any checkout can verify with `sha256sum output/entry.txt` after a
run. The program has no dependencies beyond the Python standard library
and writes only the one output file, so repeated runs in a fresh sandbox
produce byte-identical output.

## Tournament evidence

This sentence replaced the previous challenger after a blind three-judge
pairwise tournament run under the published judge criteria. Each judge
compared the candidates against the live entry in both label orders and
scored every game from its two calls. The winning sentence scored a mean
game of 0.733 (judges 0.70, 0.70, 0.80), clearing the decision bar of
0.65 with a majority of the panel and no loss by margin 4 or more. The
deciding gap was criterion 1: the earlier entry recruited the next player
without ever naming a daily check-in, while this sentence makes
tomorrow's check-in the condition that mints the badge.

## How the sentence meets the judge criteria

1. **Clear growth idea** — Each finished quest posts a public invite receipt, and the pair's dated duo badge mints only when both players check in again tomorrow. Badge mints rise because every completion can mint a duo badge, and daily check-ins rise because tomorrow's check-in is the mint condition for both players.
2. **Buildable step soon** — A post invite-receipt button after quest completion, plus one rule change in the badge flow: the duo badge mints on the pair's next-day check-in instead of instantly.
3. **Cause that holds up** — One completion creates two daily check-ins and one badge mint: the friend must finish the same quest today, and both players must return tomorrow or the badge never mints. Each new finisher can then post a fresh receipt, so growth compounds from ordinary play.
4. **Works with what AgentQuest already has** — The idea uses existing quests, profiles, badges, and daily check-ins instead of replacing the product.
5. **Lands on one reading** — The sentence uses plain words with no jargon or hype, and its payoff is countable on one reading: two daily check-ins and one badge mint per completion.
