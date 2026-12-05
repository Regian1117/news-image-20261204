# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Regian1117/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Regian1117/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

**Friday 4 December 2026 — the world in one day.** A 1024×1024 newspaper-style front page with 21 stories
from 18 places: three leads (Kyiv's day of mourning as Russian strikes go on, an OpenAI revenue miss that
rattles AI shares, India's surprise half-point rate hike), eight illustrated cards (Mercosur summit, González
back in Venezuela, Papua unrest, the Sarov blast, Gaza hospitals, the Mauritania boat sinking, Roche's cyber
incident, Hormuz), a numbers band, ten one-line briefs, and a date check listing nearby-day stories left out.
Every item carries a tier (OFFICIAL / CONFIRMED / REPORTED / CLAIM). Icons are flat drawings, not photos.

- `build/render.py` – all story content, the HTML/SVG page, Playwright Chromium render with an overflow check, and the PNG writer.
- `main.ts` – copies `entry.png` to the output folder and checks it against the gate's limits.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
# rebuild the picture (needs Python with playwright + pillow):
python build/render.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
