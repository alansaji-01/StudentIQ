
import hashlib
import json

from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]


def calculate_sha256(path):

    digest = hashlib.sha256()

    with open(path, "rb") as file:

        for chunk in iter(
            lambda: file.read(65536), b""
        ):
            digest.update(chunk)

    return digest.hexdigest()


def verify_integrity():

    manifest_path = (
        PACKAGE_ROOT / "artifact_manifest.json"
    )

    with open(manifest_path, encoding="utf-8") as file:
        manifest = json.load(file)

    for filename, expected in manifest["files"].items():

        path = (PACKAGE_ROOT / filename).resolve()

        if not path.is_relative_to(PACKAGE_ROOT):
            raise RuntimeError("Invalid artifact path.")

        if not path.is_file():
            raise FileNotFoundError(filename)

        actual = calculate_sha256(path)

        if actual != expected:
            raise RuntimeError(
                f"Integrity verification failed: {filename}"
            )

    return True
