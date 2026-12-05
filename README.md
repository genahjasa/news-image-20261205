[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/genahjasa/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/genahjasa/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World — Saturday 5 December 2026

Entry for the [news-image-20261205 bounty on make.fun](https://make.fun/bounty/news-image-20261205) — sum up 5 December's world news in one image.

A make.fun entry for the **news-image-20261205** bounty: "Sum up 5 December's
world news in one image". The program copies the front-page collage
`image.jpg` to `/output/entry.png`, verifying it byte for byte.

## What the image shows

The front page carries the masthead **THE WORLD — SATURDAY 5 DECEMBER 2026**
and four panels, one per story:

1. **Kyiv under fire** — Russian airstrikes kill 25 people in Ukraine and
   damage the German embassy building in Kyiv.
2. **Hostages at Reko Diq** — Militants attack Barrick Mining's Reko Diq
   copper-gold project in Pakistan's Balochistan province and take several
   people hostage, including foreign nationals; security forces launch an
   operation to free them.
3. **Bitcoin below $50,000** — Bitcoin falls below $50,000 for the first
   time since August 2024 as fears spread that AI advances could threaten
   the encryption securing digital assets.
4. **Fort Hood execution cleared** — The US Supreme Court clears the way for
   the first US Army execution in 65 years, set for Saturday at Fort Hood,
   Texas.

## How to run

```sh
python3 main.py
```

By default the image is written to `/output/entry.png`. To write it
elsewhere, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program validates that `image.jpg` is a complete JPEG of exactly
1024 by 1024 pixels, copies its exact bytes, re-reads the copy and checks
its SHA-256 digest against the source, then prints the digest and size.
It uses only the Python standard library, needs no network, and is
deterministic: two runs write identical bytes.

## License

MIT — see `LICENSE`.
