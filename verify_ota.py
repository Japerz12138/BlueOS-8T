"""Check ZIP integrity, A/B target metadata and payload hashes for a kebab OTA."""

import argparse
import base64
import hashlib
import struct
import zipfile


def properties(data):
    return dict(line.split("=", 1) for line in data.decode().splitlines() if "=" in line)


def verify(path):
    with zipfile.ZipFile(path) as archive:
        if len(archive.namelist()) != len(set(archive.namelist())):
            raise ValueError("Duplicate ZIP entry")
        bad = archive.testzip()
        if bad:
            raise ValueError(f"ZIP integrity failure: {bad}")
        meta = properties(archive.read("META-INF/com/android/metadata"))
        if meta.get("ota-type") != "AB" or not ({"kebab", "OnePlus8T"} & set(meta.get("pre-device", "").split("|"))):
            raise ValueError("Expected an A/B OTA explicitly targeting kebab / OnePlus8T")
        props = properties(archive.read("payload_properties.txt"))
        size = archive.getinfo("payload.bin").file_size
        if size != int(props["FILE_SIZE"]):
            raise ValueError("Payload size mismatch")
        with archive.open("payload.bin") as payload:
            header = payload.read(24)
            magic, version, manifest_size, sig_size = struct.unpack(">4sQQI", header)
            metadata_size = len(header) + manifest_size
            if magic != b"CrAU" or version != 2 or not manifest_size:
                raise ValueError("Invalid A/B payload header")
            if metadata_size != int(props["METADATA_SIZE"]) or metadata_size + sig_size > size:
                raise ValueError("Payload metadata size mismatch")
            digest = hashlib.sha256(header)
            metadata_digest = digest.copy()
            remaining = manifest_size
            while chunk := payload.read(1024 * 1024):
                digest.update(chunk)
                if remaining:
                    part = chunk[:remaining]
                    metadata_digest.update(part)
                    remaining -= len(part)
            for key, actual in (("FILE_HASH", digest), ("METADATA_HASH", metadata_digest)):
                if actual.digest() != base64.b64decode(props[key], validate=True):
                    raise ValueError(f"{key} mismatch")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip")
    args = parser.parse_args()
    try:
        verify(args.zip)
    except (ValueError, OSError, KeyError, struct.error, zipfile.BadZipFile) as exc:
        parser.exit(1, f"FAILED: {exc}\n")
    print("ZIP, OTA target, payload header and hashes passed. Signing and hardware are unverified.")
