# LabelPress

Create a clean, print-ready label sheet from a CSV file. LabelPress produces a standalone HTML document: open it in a browser, inspect the layout, and print it on A4 or US Letter paper.

![Label sheet preview](assets/labels.svg)

## Why it exists
Small batches of shelf, archive, classroom or equipment labels often do not justify a full desktop publishing workflow. LabelPress turns a simple spreadsheet export into a repeatable print layout.

## Requirements
- Python 3.9+
- No third-party dependencies

## Usage
Prepare a CSV with a header row. The first column is emphasized as the label title.

```csv
Name,Code,Location
Camera kit,CAM-04,Storage A
USB-C hub,HUB-12,Drawer 2
```

Generate three columns on A4:

```bash
python3 main.py items.csv --columns 3 --page A4 --output labels.html
```

Open `labels.html` in a browser and print at 100% scale. Use `--title` to set the document title.

## Safety and correctness
- CSV values are HTML-escaped before insertion.
- Input is read as UTF-8 with optional BOM support.
- Column count is restricted to 1–8.
- The output is a static local file; nothing is uploaded.

## Test
```bash
python3 main.py --self-test
``

## License
MIT. See [LICENSE](LICENSE).
