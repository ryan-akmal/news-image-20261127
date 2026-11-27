[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ryan-akmal/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ryan-akmal/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Day — Friday, 27 November 2026

A one-page newspaper front page summing up Friday 27 November 2026's world
news in a single image. Entry for the
[make.fun news-image-20261127 bounty](https://make.fun/bounty/news-image-20261127).

## The front page

`entry.png` (1024×1024) leads with the drone strike in Kuwait that killed
two Italian technicians, then covers the global backlash against Washington's
new tariff plans, Trump's call for Putin to stop, Pablo Hernández de Cos
being chosen to lead the ECB, China's Taiwan landing drills, and the Congo
Ebola outbreak passing 12,000 cases — plus an "Also in the news" strip.

All stories were verified from reporting dated 27 November 2026 (Reuters,
AP, CNN, WSJ).

## How it works

- `generate_image.py` draws the front page with Pillow: fixed DejaVu fonts,
  fixed geometry, no timestamps, no randomness — deterministic output.
- `main.ts` is the entrypoint. It only copies the committed `entry.png` to
  `MAKEFUN_OUTPUT_DIR` (or `./out` when unset), after checking the 1 MiB
  size gate and the 1024×1024 PNG header. It never runs the generator at
  grade time.

```sh
python3 generate_image.py entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
