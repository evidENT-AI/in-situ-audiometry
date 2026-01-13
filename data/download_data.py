#!/usr/bin/env python3
"""
Download anonymized pilot and study data from OSF.

Data is stored on OSF for GDPR compliance and reproducibility.
This script downloads the required data files to the local data/ directory.
"""

import os
import hashlib
from pathlib import Path

# TODO: Update these after uploading to OSF
OSF_PROJECT_ID = "XXXXX"  # Replace with actual OSF project ID
OSF_BASE_URL = f"https://osf.io/{OSF_PROJECT_ID}/files/osfstorage"

# Expected files and their checksums (for integrity verification)
DATA_FILES = {
    "pilot_bayes_audiograms.csv": {
        "osf_path": "pilot/bayes_audiograms.csv",
        "sha256": None,  # TODO: Add after upload
    },
    "pilot_manual_audiograms.csv": {
        "osf_path": "pilot/manual_audiograms.csv",
        "sha256": None,
    },
    "pilot_metadata.csv": {
        "osf_path": "pilot/metadata.csv",
        "sha256": None,
    },
    # Main study files (to be added)
    # "study_bayes_audiograms.csv": {...},
    # "study_manual_audiograms.csv": {...},
}


def get_data_dir() -> Path:
    """Get the data directory path."""
    return Path(__file__).parent


def download_file(osf_path: str, local_name: str) -> Path:
    """
    Download a file from OSF.

    Args:
        osf_path: Path within the OSF project
        local_name: Local filename to save as

    Returns:
        Path to downloaded file
    """
    import urllib.request

    local_path = get_data_dir() / local_name
    url = f"{OSF_BASE_URL}/{osf_path}"

    print(f"Downloading {local_name}...")
    # TODO: Implement actual download once OSF is set up
    # urllib.request.urlretrieve(url, local_path)

    print(f"  -> Would download from: {url}")
    print(f"  -> To: {local_path}")

    return local_path


def verify_checksum(filepath: Path, expected_sha256: str) -> bool:
    """Verify file integrity using SHA256 checksum."""
    if expected_sha256 is None:
        return True  # Skip verification if no checksum provided

    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)

    return sha256_hash.hexdigest() == expected_sha256


def download_all(verify: bool = True) -> None:
    """
    Download all data files from OSF.

    Args:
        verify: Whether to verify checksums after download
    """
    print("=" * 60)
    print("Downloading in-situ audiometry data from OSF")
    print("=" * 60)
    print()

    if OSF_PROJECT_ID == "XXXXX":
        print("ERROR: OSF project ID not configured.")
        print("Please update OSF_PROJECT_ID in this script after uploading data to OSF.")
        print()
        print("To upload data to OSF:")
        print("  1. Create a new OSF project at https://osf.io/")
        print("  2. Upload anonymized data files")
        print("  3. Update OSF_PROJECT_ID and checksums in this script")
        return

    data_dir = get_data_dir()

    for local_name, info in DATA_FILES.items():
        filepath = download_file(info["osf_path"], local_name)

        if verify and filepath.exists():
            if verify_checksum(filepath, info["sha256"]):
                print(f"  Checksum OK: {local_name}")
            else:
                print(f"  WARNING: Checksum mismatch for {local_name}")

    print()
    print("Download complete.")


if __name__ == "__main__":
    download_all()
