# THE WORLD TODAY — Thursday, 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/stfu-onad/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/stfu-onad/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[View the bounty on make.fun](https://make.fun/bounty/news-image-20261203)

One-page newspaper summing up the world's news of Thursday 3 December 2026,
for the make.fun bounty `news-image-20261203`.

## The image

- **Lead:** Kim Jong Un arrives in Beijing by armoured train on his first
  state visit to China in 15 years, at Xi Jinping's invitation.
- **Two giants fall:** Warren Buffett dies aged 96; Sir Michael Caine dies
  aged 93.
- **In brief:** India passes the Delimitation Bill (790 → 850 seats, 33%
  women's quota) and draws the second Test with New Zealand; a M6.8 quake
  hits southern Mexico and a M7.5 quake off Alaska's Aleutians brings a
  tsunami warning; China tested a new space weapon in orbit in October,
  the Pentagon confirms. Also: UN report on war crimes in Lebanon, MSF
  staff killed in Gaza, Iran's Starlink use, Myanmar bus crash, Kyiv
  strikes, Supreme Court rifle-ban case, OpenAI countersuing Apple,
  Pantone's 'Aqua Splash', Sinner's knee surgery, and the Word of the
  Year: 'slopaganda'.

## Files

- `entry.png` — the newspaper, 1024×1024, drawn by `draw.py`
- `draw.py` — Pillow script that composes the page (masthead, headlines,
  flat illustration, briefs, footer)
- `main.ts` — the entry program: copies `entry.png` to `/output/entry.png`
  (Node 22, standard library only) and checks the gate's picture limits

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

The program runs twice and writes the same bytes both times (verified
locally, sha256 `052cc87c9fe03039b8edc97e570c2d4199c7226ec4b9d598f85598eb5b7ed525`).

## Sources

News verified against reporting published 3 December 2026 (Reuters,
Washington Post, UN reporting, and same-day news roundups).
