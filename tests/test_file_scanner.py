
from pathlib import Path

from app.ingestion.file_scanner import collect_evidence


def test_collect_evidence(tmp_path):

    source = tmp_path / "cashtran"
    destination = tmp_path / "evidence"

    source.mkdir()

    java_file = source / "AuthService.java"
    java_file.write_text(
        "public class AuthService {}",
        encoding="utf-8",
    )

    config_file = source / "application.properties"
    config_file.write_text(
        "spring.datasource.password=secret123\n"
        "server.port=8080\n",
        encoding="utf-8",
    )

    local_config = source / "application-local.properties"
    local_config.write_text(
        "spring.datasource.password=private123",
        encoding="utf-8",
    )

    build_directory = source / "target"
    build_directory.mkdir()

    (build_directory / "Generated.java").write_text(
        "generated content",
        encoding="utf-8",
    )

    collected = collect_evidence(
        str(source),
        str(destination),
    )

    assert len(collected) == 2

    java_output = destination / "source_code" / "AuthService.java"
    config_output = (
        destination / "configuration" / "application.properties"
    )

    assert java_output.exists()
    assert config_output.exists()

    assert not local_config.name in [
        item["source_path"] for item in collected
    ]

    config_content = config_output.read_text(encoding="utf-8")

    assert "secret123" not in config_content
    assert "[REDACTED]" in config_content
    assert "8080" in config_content

    assert not (
        destination / "source_code" / "Generated.java"
    ).exists()
