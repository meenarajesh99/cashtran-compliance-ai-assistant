
from pathlib import Path
import re
import shutil


EXCLUDED_DIRS = {
    ".git",
    ".idea",
    ".vscode",
    "target",
    "build",
    "dist",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
}

EXCLUDED_FILES = {
    ".env",
    ".env.local",
    "application-local.properties",
    "credentials.json",
    "secrets.json",
}

ALLOWED_EXTENSIONS = {
    ".java",
    ".properties",
    ".yml",
    ".yaml",
    ".xml",
}

SENSITIVE_KEY_PATTERN = re.compile(
    r"(password|secret|token|api[_-]?key|"
    r"client[_-]?secret|private[_-]?key|"
    r"datasource\.username)",
    re.IGNORECASE,
)


def sanitize_content(content: str) -> str:
    """Redact sensitive values in configuration files."""

    sanitized_lines = []

    for line in content.splitlines():
        stripped = line.strip()

        if not stripped or stripped.startswith(("#", "!")):
            sanitized_lines.append(line)
            continue

        if "=" in line:
            key, _ = line.split("=", 1)

        elif ":" in line:
            key, _ = line.split(":", 1)

        else:
            sanitized_lines.append(line)
            continue

        if SENSITIVE_KEY_PATTERN.search(key):
            separator = "=" if "=" in line else ":"
            indentation = line[:len(line) - len(line.lstrip())]
            sanitized_lines.append(
                f"{indentation}{key.strip()}{separator} [REDACTED]"
            )
        else:
            sanitized_lines.append(line)

    return "\n".join(sanitized_lines) + "\n"


def classify_file(file_path: Path) -> str:
    """Determine the evidence category."""

    if "test" in file_path.parts or file_path.name.endswith("Test.java"):
        return "tests"

    if file_path.suffix in {".properties", ".yml", ".yaml", ".xml"}:
        return "configuration"

    return "source_code"


def collect_evidence(
    source_directory: str,
    evidence_directory: str,
) -> list[dict]:

    source = Path(source_directory).resolve()
    destination = Path(evidence_directory).resolve()

    if not source.is_dir():
        raise FileNotFoundError(
            f"CashTran source directory not found: {source}"
        )

    if source == destination or source in destination.parents:
        raise ValueError(
            "Evidence destination must not be inside the source directory."
        )

    collected_files = []

    for file_path in source.rglob("*"):

        if not file_path.is_file():
            continue

        relative_path = file_path.relative_to(source)

        if any(part in EXCLUDED_DIRS for part in relative_path.parts):
            continue

        if file_path.name in EXCLUDED_FILES:
            continue

        if file_path.suffix.lower() not in ALLOWED_EXTENSIONS:
            continue

        category = classify_file(relative_path)

        output_directory = destination / category
        output_directory.mkdir(parents=True, exist_ok=True)

        output_path = output_directory / relative_path
        output_path.parent.mkdir(parents=True, exist_ok=True)

        try:
            content = file_path.read_text(encoding="utf-8")

            sanitized_content = sanitize_content(content)

            output_path.write_text(
                sanitized_content,
                encoding="utf-8",
            )

            collected_files.append({
                "source_path": str(relative_path),
                "evidence_path": str(
                    output_path.relative_to(destination)
                ),
                "category": category,
            })

        except (UnicodeDecodeError, OSError) as exc:
            print(f"Skipped {relative_path}: {exc}")

    return collected_files
