#!/usr/bin/env python3
"""
Generate LineageOS 24.0 / BlueOS 1.0 Updater v2 JSON (updates/kebab.json)
from a built signed OTA ZIP for GitHub Releases hosting.

Usage:
    python scripts/generate_ota_json.py \
        --zip release/BlueOS-1.0-kebab-20261202.zip \
        --tag v1.0-20261202 \
        --repo Japerz12138/BlueOS-8T \
        --out updates/kebab.json
"""

import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_ota_metadata(zip_path: Path) -> dict[str, str]:
    meta: dict[str, str] = {}
    with zipfile.ZipFile(zip_path, "r") as zf:
        raw = zf.read("META-INF/com/android/metadata").decode("utf-8", errors="replace")
    for line in raw.splitlines():
        line = line.strip()
        if "=" in line:
            k, v = line.split("=", 1)
            meta[k.strip()] = v.strip()
    return meta


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate BlueOS / LineageOS 24.0 OTA JSON")
    parser.add_argument("--zip", required=True, help="Path to signed BlueOS OTA ZIP")
    parser.add_argument("--tag", required=True, help="GitHub Release tag (e.g. v1.0-20261202)")
    parser.add_argument("--repo", default="Japerz12138/BlueOS-8T", help="GitHub owner/repo")
    parser.add_argument("--version", default="24.0", help="LineageOS / BlueOS base version")
    parser.add_argument("--type", default="UNOFFICIAL", help="Build type (matches ro.lineage.releasetype)")
    parser.add_argument("--out", default="updates/kebab.json", help="Output JSON path")
    parser.add_argument("--append", action="store_true", help="Prepend to existing updates list instead of replacing")
    args = parser.parse_args()

    zip_path = Path(args.zip).resolve()
    if not zip_path.is_file():
        raise SystemExit(f"ERROR: ZIP not found: {zip_path}")

    meta = parse_ota_metadata(zip_path)
    timestamp = int(meta["post-timestamp"])
    patch_level = meta.get("post-security-patch-level")
    sdk_level = int(meta["post-sdk-level"]) if "post-sdk-level" in meta else None
    ota_prop_files = meta.get("ota-streaming-property-files") or meta.get("ota-property-files")

    size = zip_path.stat().st_size
    digest = sha256_file(zip_path)
    filename = zip_path.name
    url = f"https://github.com/{args.repo}/releases/download/{args.tag}/{filename}"

    file_entry: dict[str, object] = {
        "filename": filename,
        "sha256": digest,
        "size": size,
        "url": url,
    }
    if patch_level:
        file_entry["os_patch_level"] = patch_level
    if sdk_level is not None:
        file_entry["os_sdk_level"] = sdk_level
    if ota_prop_files:
        file_entry["ota_property_files"] = ota_prop_files

    build_entry = {
        "datetime": timestamp,
        "files": [file_entry],
        "type": args.type,
        "version": args.version,
    }

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    builds = [build_entry]
    if args.append and out_path.is_file():
        try:
            existing = json.loads(out_path.read_text(encoding="utf-8"))
            if isinstance(existing, list):
                builds.extend(b for b in existing if b.get("datetime") != timestamp)
        except Exception:
            pass

    out_path.write_text(json.dumps(builds, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} ({len(builds)} build(s))")
    print(f"  filename:  {filename}")
    print(f"  datetime:  {timestamp}")
    print(f"  size:      {size}")
    print(f"  sha256:    {digest}")
    print(f"  url:       {url}")


if __name__ == "__main__":
    main()
