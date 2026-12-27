# jpg-to-pdf-cli

A fast, lightweight Python CLI tool to combine one or more JPG/JPEG images (or entire folders of images) into a single PDF. Automatically handles EXIF orientation tags from cameras and mobile devices.

## Installation

```bash
git clone [https://github.com/imalamg7-hash/jpg-to-pdf-cli.git](https://github.com/imalamg7-hash/jpg-to-pdf-cli.git)
cd jpg-to-pdf-cli
pip install -r requirements.txt
```

## Usage

Convert specific images:
```bash
python jpg_to_pdf.py img1.jpg img2.jpg -o document.pdf
```

Convert an entire folder of JPGs (sorted alphabetically):
```bash
python jpg_to_pdf.py ./photos -o album.pdf
```

Adjust compression quality (default is `90`):
```bash
python jpg_to_pdf.py ./photos -o album.pdf -q 80
``` 
