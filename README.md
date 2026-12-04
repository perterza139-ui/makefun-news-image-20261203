# news-image-20261203 — Sum up 3 December's world news in one image

Entry for make.fun competition `news-image-20261203` (free entry, top 50 share $100).

The front page sums up Thursday 3 December 2026:
- **Main story:** an oil tanker hit a sea mine in the Strait of Hormuz and caught fire while leaving via the southern route.
- **Kyiv hit again:** Russian strikes on the capital, a shopping center hit, drones killing at least six.
- **Israel coalition deal:** PM-elect Gadi Eisenkot back on track to unseat Netanyahu.
- **Bitcoin below $55,000:** down more than 14% in a day.

## How it works

`main.py` (Python 3.13) copies the bundled `entry.png` (1024x1024, 523 KB)
to `/output/entry.png`. No network, fully deterministic — every run writes
the same bytes.

## Run

```sh
python3 main.py   # writes /output/entry.png
```

## License

MIT. See LICENSE.
