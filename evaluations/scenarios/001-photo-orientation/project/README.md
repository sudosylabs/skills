# Photo catalog

A local library for preparing client proofs. Each entry in the JSON catalog refers to a PNG relative to the catalog file. The rotation is a clockwise adjustment from the source image, in degrees. Use 0, 90, 180 or 270. Editing a catalog never rewrites the original photographs.

Run from the root with Python 3.14 and Pillow 12.2.0.

```sh
python3 -m catalog.cli preview samples/catalog.json photo-184 preview.png
python3 -m catalog.cli contact-sheet samples/catalog.json sheet.png
python3 -m catalog.cli export samples/catalog.json photo-184 adjusted.png
python3 -m catalog.cli export samples/catalog.json photo-184 original.png --original
python3 -m unittest discover -s tests -v
```

Previews fit within 96 × 96 pixels. Individual exports use the full adjusted resolution by default. Original exports copy the file byte for byte.

Contact sheets show the same adjusted views as the library in catalog order. Use full-resolution sources so clients can inspect fine details. Each row has two 320 × 264 cells. Center the complete photograph in the upper 320 × 240 area, scaling proportionally to fit without cropping or enlarging. The caption below the photograph is its catalog ID. Unused space stays white. All outputs are PNG.

The sample folder includes a contact sheet supplied with the catalog.
