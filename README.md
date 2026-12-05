# LabelPress

Turn a CSV export into a print-ready HTML label sheet. The output is a standalone local document: preview it in a browser and print on A4 or US Letter paper.

![Label grid](assets/activity.svg)

## Features
- Configurable 1–8 column layout
- A4 and US Letter page sizing
- First CSV column becomes the label heading
- HTML escaping for safe text output
- No third-party dependencies or network requests

## Example
Create `items.csv`:
```csv
Name,Code,Location
Camera kit,CAM-04,Storage A
USB-C hub,HUB-12,Drawer 2
```
Run:
```bash
python3 main.py items.csv --columns 3 --page A4 --output labels.html
python3 main.py --self-test
```
Open `labels.html` and print at 100% scale. Requires Python 3.9+.

## License
MIT. See [LICENSE](LICENSE).
