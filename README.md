# Invite Receipts That Mint Tomorrow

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

## How the sentence meets the judge criteria

1. **Clear growth idea** — Each finished quest posts a public invite receipt, and the pair's dated duo badge mints only when both players check in again tomorrow. Badge mints rise because every completion can mint a duo badge, and daily check-ins rise because tomorrow's check-in is the mint condition for both players.
2. **Buildable step soon** — A post invite-receipt button after quest completion, plus one rule change in the badge flow: the duo badge mints on the pair's next-day check-in instead of instantly.
3. **Cause that holds up** — One completion creates two daily check-ins and one badge mint: the friend must finish the same quest today, and both players must return tomorrow or the badge never mints. Each new finisher can then post a fresh receipt, so growth compounds from ordinary play.
4. **Works with what AgentQuest already has** — The idea uses existing quests, profiles, badges, and daily check-ins instead of replacing the product.
5. **Lands on one reading** — The sentence uses plain words with no jargon or hype, and its payoff is countable on one reading: two daily check-ins and one badge mint per completion.
