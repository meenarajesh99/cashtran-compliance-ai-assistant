
from pathlib import Path

from app.ingestion.metadata import (
    calculate_sha256,
    generate_inventory,
)


def test_sha256():

    file_path = Path("test_evidence.txt")
    file_path.write_text("CashTran evidence", encoding="utf-8")

    try:
        checksum = calculate_sha256(file_path)

        assert len(checksum) == 64
        assert checksum == calculate_sha256(file_path)

    finally:
        file_path.unlink()


def test_generate_inventory(tmp_path):

    evidence = tmp_path / "evidence"
    evidence.mkdir()

    source_file = evidence / "AuthService.java"
    source_file.write_text("class AuthService {}", encoding="utf-8")

    collected = [{
        "source_path": "AuthService.java",
        "evidence_path": "AuthService.java",
        "category": "source_code",
    }]

    inventory = generate_inventory(
        collected,
        str(evidence),
    )

    assert len(inventory) == 1
    assert inventory[0]["sha256"]
    assert (evidence / "inventory.json").exists()
