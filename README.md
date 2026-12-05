# news-image-20261204

[![make.fun competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/competitions/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/vivivexa/news-image-20261204/rank.svg)](https://make.fun/competitions/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/vivivexa/news-image-20261204/reward.svg)](https://make.fun/competitions/news-image-20261204)

Final-edition entry for the make.fun competition "Sum up 4 December's
world news in one image".

`entry.png` is a 1024x1024 front page for Friday 4 December 2026: 31
stories dated to that day across six continents, 13 drawn scenes, a
numbers band and a map with pins 1-13. Kyiv's day of mourning for 14
killed leads; India's surprise half-point rate hike to 6.00% and Iran's
unverified Hormuz mine claims follow; US payrolls shrink by 6,000 in
the day's other big result. Confirmed, official and claim labels
separate what happened from what is only asserted, and a date-check
strip names the 3 December stories deliberately left out.

`main.py` (Python 3, standard library only) validates the image as a
complete PNG inside the contest limits and writes it byte for byte to
the output directory. Two runs produce identical bytes.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).

## License

MIT. See [LICENSE](LICENSE).
