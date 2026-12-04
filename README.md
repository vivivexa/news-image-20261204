# news-image-20261204

[![make.fun competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/competitions/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/vivivexa/news-image-20261204/rank.svg)](https://make.fun/competitions/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/vivivexa/news-image-20261204/reward.svg)](https://make.fun/competitions/news-image-20261204)

Entry for the make.fun competition "Sum up 4 December's world news in
one image".

`entry.png` is a 1024x1024 front page for Friday 4 December 2026:
52 dated stories across 12 regions and 11 drawn scenes, with the day
in numbers at the top. Kyiv's Friday day of mourning leads; five
Hormuz mine claims are shown as claims with none confirmed; the WMO
update puts the strongest El Nino since 1950 at its December-January
peak. Official, confirmed, claim and due-today labels separate what
happened from what is only asserted or still scheduled, and a DATE
CHECK strip ties each lead story to the day it belongs to.

`main.py` (Python 3, standard library only) validates the image as a
complete PNG inside the contest limits and writes it byte for byte
to the output directory. Two runs produce identical bytes.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).

## License

MIT. See [LICENSE](LICENSE).
