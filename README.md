# news-image-20261127 — The World Today: Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/hurulsufi12-art/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/hurulsufi12-art/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image summing up the world's news of **Friday 27 November 2026** — a
newspaper front page, "THE WORLD TODAY", with six stories from the day:

1. **Kuwait** — an alleged Iranian drone strike kills two Italian technicians;
   Iran denies any role.
2. **Gaza** — Israeli strikes kill ten people, including a Hamas deputy
   minister; Hamas weighs its response.
3. **New Zealand** — the final election count is released; the governing
   coalition's two-seat majority is on the line.
4. **Britain** — net migration falls to 77,000, the lowest since 1997.
5. **Congo** — Ebola cases pass 12,000, with 5,904 dead, in the
   second-largest outbreak on record.
6. **World Chess Championship** — Gukesh and Sindarov draw a marathon Game 3;
   the title match is level.

## How it works

`entry.png` is a pre-rendered 1024×1024 PNG (drawn with a build-time script,
flat illustration style, DejaVu fonts). `main.py` — Python standard library
only, no network — validates the PNG (signature, size ≤ 1 MiB, dimensions ≤
1024×1024, every chunk's CRC, IEND present) and copies it byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), so both runs write
identical bytes.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
