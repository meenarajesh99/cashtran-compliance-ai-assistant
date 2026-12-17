
import hashlib
import json

from datetime import datetime, timezone
from pathlib import Path


def calculate_sha256(file_path: Path) -> str:
    """Calculate SHA-256 checksum for an evidence file."""

    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def generate_inventory(
    collected_files: list[dict],
    evidence_directory: str,
) -> list[dict]:

    root = Path(evidence_directory).resolve()
    inventory = []

    for item in collected_files:
        evidence_path = root / item["evidence_path"]

        if not evidence_path.is_file():
            continue

        inventory.append({
            **item,
            "sha256": calculate_sha256(evidence_path),
            "file_size_bytes": evidence_path.stat().st_size,
            "collected_at": datetime.now(
                timezone.utc
            ).isoformat(),
        })

    inventory_path = root / "inventory.json"
    inventory_path.parent.mkdir(parents=True, exist_ok=True)

    inventory_path.write_text(
        json.dumps(inventory, indent=4),
        encoding="utf-8",
    )

    return inventory
