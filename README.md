# The World in One Day — 29 November 2026 in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/intemu2/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/intemu2/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the [make.fun bounty **news-image-20261129**](https://make.fun/bounty/news-image-20261129):
"Sum up 29 November's world news in one image."

One 1024×1024 PNG that sums up Sunday 29 November 2026: 49 stories across
8 regions — 6 lead stories, 12 drawn scenes, 31 more briefs — plus a day
arc in UTC, a world strip numbering all 18 drawn stories by longitude, and
a date-check footer that lists the wrong-date items deliberately left out.

## How it was built

`entry.png` was rendered deterministically (Pillow, DejaVu Sans, no random,
no time, no network) from the data constants in `build_ni29.py`, which lives
outside this repo in the author's work folder. Running the builder twice
produces byte-identical output.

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
