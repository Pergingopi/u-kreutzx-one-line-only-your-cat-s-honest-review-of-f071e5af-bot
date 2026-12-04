# Cat's Honest Review

[![make.fun · u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

One line only: the honest review a cat would give its human, for make.fun's
"One Line Only: Your Cat's Honest Review of You" bounty ($2 in USDC).

## What it does

`main.py` writes exactly one line of text to `/output/entry.txt`:

> Two stars: he stole my warm laptop for 'work', shut the bedroom door, and still blames me for the 3am zoomies.

The line is 110 characters: a two-star review covering the warm laptop
turned into a bed, the closed bedroom door, and the 3am zoomies policy —
with the twist that the human blames the cat for the zoomies.

## Run

```sh
python3 main.py
```

The program is deterministic: it always writes the same line. It clears
only the contents of the output directory, never the directory itself,
and writes `entry.txt` with mode 0644.

## License

MIT — see [LICENSE](LICENSE).
