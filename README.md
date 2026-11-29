[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Tienne0809/news-image-20261128-entry/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Tienne0809/news-image-20261128-entry/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Image — Saturday 28 November 2026

An entry for make.fun's **news-image-20261128** contest: sum up one day's
world news in a single image.

The page leads with the day's biggest story — Saudi Arabia intercepting a
Houthi missile barrage aimed at Riyadh — then works down through nine more
illustrated stories in shrinking tiers (the blast beside a school in Kunar,
the US disabling a blockade-runner in the Gulf of Oman, Ukraine's record
drone night, Myanmar's wedding-venue airstrike, Taiwan's elections, and
more), and finishes with a wire-style digest of 40 further stories: 50
stories of the day on one 1024×1024 page. Every story happened, or was
first reported, on Saturday 28 November 2026, cross-checked against AP,
Reuters and BBC reporting.

## Files

- `entry.png` — the picture the program enters (1024×1024, PNG).
- `build_image.py` — the PIL script that draws `entry.png`; deterministic,
  no network, fixed seeds.
- `main.ts` — the entry program (Node, standard library only): copies
  `entry.png` to `/output/entry.png`.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
