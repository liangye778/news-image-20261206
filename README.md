# The World in One Day — Sunday, 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/liangye778/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/liangye778/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

One image summing up the world's news of Sunday, 6 December 2026:
30 stories across 6 regions, with a date-check box and a dated timeline strip.

- Lead: Five tankers hit by explosions and fire in the Strait of Hormuz
  (Iran's claim; UK maritime authorities confirm at least two struck by
  projectiles off the UAE), days after a US F-16 went down nearby.
- Also: Bitcoin falls below $42,000; Nidal Hasan executed by firing squad
  at Fort Hood, the first US military firing squad since WWII; 26 killed
  in a Fujian highway tunnel fire; militants attack the Reko Diq mine in
  Pakistan; MI6 says 600,000+ Russian troops killed in Ukraine; a Houthi
  missile over Riyadh is intercepted.
- 23 more stories from Washington to Brasilia, plus F1, football, chess
  and cricket. Events from 2–5 Dec are dated in the timeline or in their
  card, never presented as 6 Dec headlines.

## Build

`draw.py` (Python 3, Pillow, DejaVu/Liberation fonts) draws `entry.png`
(1024×1024, under 1 MiB, byte-identical on every run). `main.ts` (Node 22,
standard library only) copies it to the output directory.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Facts were researched from AP, Reuters and AFP wires, the UN, UKMTO,
CENTCOM and national wires on the morning of 6 December 2026. See PREP.md.
