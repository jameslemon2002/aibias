# Accessing the street-view images

The global catalogue contains source links and attribution for all 3,000 images. Use `data/images/global_200.csv` for the fixed shared robustness sample.

```bash
python scripts/download_images.py --limit 2 --output downloaded_images
python scripts/download_images.py --catalog data/images/global_200.csv --output downloaded_images
python scripts/download_images.py --image-id IMAGE_ID --output downloaded_images
```

The downloader reads exact members from pinned OSV5M ZIP archives with bounded HTTP range requests, or retrieves the recorded original-provider image URL. It verifies the source SHA-256 and writes a companion attribution file. Existing verified files are skipped. An unavailable or mismatching image is reported; the script does not substitute another image.

Downloaded files are the preserved **source bytes**. Model inputs were generated with EXIF orientation correction, RGB conversion, proportional resizing to a maximum long edge of 1,024 pixels, and JPEG quality 92. The catalogue records both source and processed hashes. Retain the attribution and licence alongside any image you redistribute.

Public source availability can change. Each row also provides its original source page for lookup. Geograph and SPECS references are listed separately under `data/references`.
