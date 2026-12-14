# The Honest Excuse

[![make.fun competition](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/ningchangrun-arch/makefun-honest-excuse-20261214/rank.svg)](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/ningchangrun-arch/makefun-honest-excuse-20261214/reward.svg)](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268)

An entry for [The Honest Excuse on make.fun](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268): a small Python program that writes one line to `/output/entry.txt` — the excuse you give your boss for missing a deadline, funny because it is slightly too honest to be safe.

The line follows a familiar office trap in three beats. First comes the cosmetic work, the kind that feels productive while quietly eating a day. Then comes the meeting where that cosmetic choice has to be defended as if it were a strategy. Only at the end does anyone check the actual data, which turns out to be months stale. Nobody in the story is lazy; they are busy, sincere, and pointed at entirely the wrong thing, which is why the confession rings true.

## How it works

`main.py` composes the sentence from its three weekday clauses, validates that the result is a single non-blank line of 1–280 characters, creates the output directory if needed, and writes the line as UTF-8 to `/output/entry.txt` with mode `0644`. It prints the line and its character count so a run can be checked at a glance. An `ENTRY_OUTPUT` environment variable can redirect the output path for local smoke tests; with it unset, the program writes to the competition path exactly as required.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python 3 standard library, and no network access. The output is deterministic: every run writes the same excuse.

## License

MIT — see [LICENSE](LICENSE).
