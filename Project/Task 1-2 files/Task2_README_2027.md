# Task 2 — VFM technical notes

These notes accompany **Task 2** of the *Data Science for Applied Economics Research Project*. The project instructions define the assignment and deliverables; this file is only a guide to getting started with the data and code.

## Files and community locations

- **`ea_locations_w4.csv`** is the supplied Wave 4 enumeration-area (EA) location file. It has 517 EAs, of which 516 have usable released coordinates. Join it to the community survey using the combined key `state`, `lga`, and `ea` (not `ea` alone). The `eligible_location` flag identifies the one EA without a resolved location; keep its geographic measures missing.
- `latitude` and `longitude` are anonymized, displaced WGS84 coordinates, **not** original household locations or EA boundaries. Consider this uncertainty when choosing and explaining spatial support.
- **`vfm_acquisition_starter.py`** is an example of public S3 access and GeoTIFF inspection. It does not construct exposure measures or download the entire season.

## Accessing the VFM imagery

The relevant source is NOAA's public `noaa-jpss` S3 bucket, **five-day VIIRS Flood Mapping (VFM)** products, tile **GLB095**. For Task 2, select files with composite **end dates May 1–October 31, 2018**. The verified selection contains **184 GeoTIFFs, approximately 3.65 GB**; allow additional space for intermediate outputs.

Install/use `boto3` and `rasterio` in your course Python environment. From the directory containing the starter script, try:

```bash
python vfm_acquisition_starter.py --cache-dir "PATH_TO_LOCAL_CACHE"
python vfm_acquisition_starter.py --cache-dir "PATH_TO_LOCAL_CACHE" --download-one
```

The starter lists **May only** and optionally downloads **one file**. Extend the listing to cover May–October. It uses unsigned access; no AWS account or credentials are required. Store imagery in a writable **local, nonsynchronized folder** rather than a cloud-synced course repository when possible. Check file sizes, reuse existing downloads, and test with a few files before downloading the full selection.

## An efficient processing approach

1. Inspect filename observation dates, raster CRS, bounds, resolution, nodata, and value metadata. Adjacent five-day composites overlap; a positive composite does not represent an independent flood event or a count of flooded days.
2. Define and justify the area associated with each released EA location. Precompute raster windows or spatial supports when practical.
3. **Process one composite at a time**, reusing the open raster for all relevant EAs rather than reopening all 184 files separately for each community. Track flood detections and *usable observations* separately, and save intermediate results so work can resume after interruption.

The raster values are categorical; do not average raw class codes. In these archived files, **code 100 is indeterminate**: treat it as neither a confirmed flood detection nor a valid nonflood observation. Cloud, fill, and other unavailable values must not silently become zero flood exposure. Consult the legend and file metadata to identify the other classes and justify your measure.

**Documentation:** [VFM archive and training resources](https://www.ssec.wisc.edu/flood-map-demo/archive-and-training-links/), [product description](https://www.ssec.wisc.edu/flood-map-demo/flood-products/), and [GeoTIFF value legend](https://www.ssec.wisc.edu/flood-map-demo/wp-content/uploads/sites/38/2021/11/AOI_list_10182020.png). For raster and spatial processing, reuse the relevant course notebooks.
