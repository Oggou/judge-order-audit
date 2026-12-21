# Does an LLM judge pick the same answer twice?

A judge compared the same two responses in reversed order across **50 diagnostic prompts**. On **14 of 50** it picked a different model the second time. The tuned model received 42% of votes when shown first and 26% when shown second.

The [50 pairs of A/B verdicts](evidence/verdicts.csv) come from a Merium evaluation. The audit checks the four aggregate counts against that export. No training data, private responses, prompts, model weights, service endpoints or credentials are included.

## Reproduce the arithmetic

Python 3.10+ and the standard library are enough.

```sh
python -B audit.py
python -B -m unittest -v
```

First comparison · A = tuned, B = stock. Second comparison · A = stock, B = tuned. Translate the labels back to model identities before counting wins.

| Verdict pair | Count | Meaning |
|---|---:|---|
| AA | 11 | Judge picked the first option twice. Winner changed. |
| AB | 10 | Tuned model won both times. |
| BA | 26 | Stock model won both times. |
| BB | 3 | Judge picked the second option twice. Winner changed. |

Crediting a split pair half a win gives the tuned model (10 + 14 / 2) / 50 = **34%** on this subset. The [calculator](audit.py) accepts the [aggregate table](counts.json) or a generator of anonymous paired decisions via `count_pairs`. The tests include all four mappings and reject incomplete or repeated verdicts.

## What the comparison supports

These were 50 diagnostic items drawn from a larger 272-prompt continuation set. Each prompt contributes one pair. The sample shows instability under repeated judging with a swap. One repetition per order cannot disentangle position from judge randomness. Preference here measures writing quality as assessed by one judge. It says nothing about child safety, visual moderation or overall model superiority.

The historical scorer was revised to compare matched word counts capped at 160, evaluate both orders and split inconsistent verdicts. This release reconstructs the diagnostic counts only. A stronger follow-up would randomize ordering, repeat each unchanged order, and measure the swap effect relative to same-order disagreement on fresh prompts.

The July export preserves only the verdict columns. Those columns are enough to recount the votes. Repeating the judgments would require the original prompts and responses, which remain private.

Re-uploaded in December 2026 to clean up the repository history. See [IMPORT.md](IMPORT.md) for original work dates.
