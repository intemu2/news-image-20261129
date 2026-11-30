# The World in One Day — 29 November 2026 in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/intemu2/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/intemu2/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the [make.fun bounty **news-image-20261129**](https://make.fun/bounty/news-image-20261129):
"Sum up 29 November's world news in one image."

One 1024×1024 PNG that sums up Sunday 29 November 2026: 46 stories across
14 regions and 46 granular fields — a dominant Spain lead (two-thirds wide,
with a drawn parliament hemicycle and seat bar chart), an enlarged world map
with 12 numbered pins at the top right, 11 more cards with detailed drawn
scenes specific to each story, a UTC timeline, and a date-check footer that
lists the wrong-date items deliberately left out.

## How it was built

`entry.png` was rendered deterministically (Pillow, DejaVu Sans, no random,
no time, no network) from the data constants in `build_ni29_v3.py`, which lives
outside this repo in the author's work folder. Running the builder twice
produces byte-identical output. This v3 revises the v2 entry (dev 97.98%):
the same 46 verified stories, with all 12 scenes redrawn as detailed
illustrations instead of abstract icons, a larger Spain lead, a larger map,
46 granular field tags, and larger card text.

Every story was verified independently against primary reporting
(Reuters, BBC, Al Jazeera, Guardian, Le Monde, WSJ, France 24, PBS, CBS,
Yonhap, SCMP, RFI, RNZ, UPI, ANSA, The Hindu) to have happened or been
first reported on Sunday 29 November 2026. Claims are labelled CLAIM and
noted as unverified in the footer. Items that look like 29 November news
but are not — the Taiwan vote, the Victoria election, the Kunar blast, the
LA quake, the Falklands ruling, the Palmeiras final (all Saturday 28 Nov),
the Binance hack (29 October), the Trump tariffs (25 Nov), the United
Fidelity closure (Friday 27 Nov) — are listed in the footer as left out.

## Run

```sh
python3 main.py
# writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
```

Stdlib only. License: MIT.
