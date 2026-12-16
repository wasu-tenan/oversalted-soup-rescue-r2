# Save the Oversalted Soup — rescue plan

[![make.fun · u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![make.fun rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/wasu-tenan/oversalted-soup-rescue-r2/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![make.fun reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/wasu-tenan/oversalted-soup-rescue-r2/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

A program that writes one rescue plan for a full pot of far-too-salty
vegetable soup, with guests arriving in twenty minutes and only ordinary
staples in the kitchen.

The plan is built on the one fix that really cuts salt: dilution. It
ladles 1.5 litres out of the 4-litre pot and freezes it as salty stock
(not waste), replaces it with the same volume of unsalted staples —
boiling water, tinned tomatoes and beans, diced potato and carrot, dried
herbs — simmers for ten minutes, tastes, swaps another 500ml only if the
soup is still too salty, and finishes with a small measured mask of lemon
juice, sugar and butter. Acid, sugar and fat only soften saltiness; the
swap is what removes over a third of the salt. Total time: 19 minutes.

## Run

```sh
python3 main.py
```

This writes the plan to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to
write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The entry is 115 words and 643 characters, inside the 120-word limit and
the 1–780 character gate. `main.py` checks both limits, the 20-minute
budget and the closing why-line before writing anything, and prints the
counts it verified:

```text
wrote /output/entry.txt: 115 words, 643 chars
```

No dependencies beyond the Python 3 standard library.
