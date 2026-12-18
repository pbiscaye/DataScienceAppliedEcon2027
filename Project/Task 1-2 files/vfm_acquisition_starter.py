"""List one month of VFM objects; optionally retrieve and inspect ONE file.

Run with --cache-dir PATH. Add --download-one only after inspecting the listing.
Adapt the listing for the assignment period; this is not a batch downloader or
an exposure-construction script. Requires boto3 and rasterio.
"""
import argparse
from datetime import datetime
from pathlib import Path
import re

import boto3
from botocore import UNSIGNED
from botocore.config import Config
import rasterio

BUCKET = "noaa-jpss"
PREFIX = "JPSS_Blended_Products/VFM_5day_GLB/TIF/2018/05/"
TILE = "GLB095_"
FIRST_END_DATE = "2018-05-01"
LAST_END_DATE = "2018-10-31"


def composite_times(key):
    # Final digits in these archived timestamps represent fractional seconds.
    match = re.search(r"_s(\d{14})\d_e(\d{14})\d_", key)
    if match is None:
        raise ValueError(f"Unrecognized VFM filename: {key}")
    start, end = match.groups()
    return datetime.strptime(start, "%Y%m%d%H%M%S"), datetime.strptime(end, "%Y%m%d%H%M%S")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--download-one", action="store_true")
    args = parser.parse_args()
    s3 = boto3.client("s3", config=Config(signature_version=UNSIGNED,
        connect_timeout=20, read_timeout=60, retries={"max_attempts": 3}))

    selected = []
    pages = s3.get_paginator("list_objects_v2")
    for page in pages.paginate(Bucket=BUCKET, Prefix=PREFIX):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            if TILE not in key or not key.endswith(".tif"):
                continue
            start, end = composite_times(key)
            if FIRST_END_DATE <= end.date().isoformat() <= LAST_END_DATE:
                selected.append({"key": key, "bytes": obj["Size"], "start": start, "end": end})
    selected.sort(key=lambda obj: obj["end"])
    print(f"This prefix: {len(selected)} selected files; {sum(o['bytes'] for o in selected)/1e9:.3f} GB")
    for obj in selected[:3]:
        print(Path(obj["key"]).name, obj["start"], obj["end"], obj["bytes"], "bytes")
    if not selected:
        raise RuntimeError("No matching objects: check the prefix, dates, and tile.")

    # Demonstration: ONE object, never a loop over all selected downloads.
    example = selected[0]
    path = args.cache_dir.expanduser() / Path(example["key"]).name
    if path.exists():
        if path.stat().st_size != example["bytes"]:
            raise RuntimeError(f"Unexpected existing file size: inspect {path} before retrying.")
        print("Reusing cached file:", path)
    elif args.download_one:
        path.parent.mkdir(parents=True, exist_ok=True)
        partial = path.with_suffix(".tif.part")
        s3.download_file(BUCKET, example["key"], str(partial))
        if partial.stat().st_size != example["bytes"]:
            raise RuntimeError("Incomplete download; final cached filename was not created.")
        partial.replace(path)
        print("Downloaded one example:", path)
    else:
        print("Listing only. Add --download-one to retrieve the first example.")
        return

    with rasterio.open(path) as src:
        print("CRS:", src.crs, "bounds:", src.bounds)
        print("Resolution:", src.res, "shape:", src.shape)
        print("Bands:", src.count, "dtype:", src.dtypes, "nodata:", src.nodata)
        print("Metadata:", src.meta)
        print("File tags:", src.tags())
        print("Band tags:", src.tags(1))


if __name__ == "__main__":
    main()
