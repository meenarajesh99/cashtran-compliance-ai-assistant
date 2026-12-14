
# ==========================================
# CashTran Compliance AI Assistant
# Project Structure Generator
# ==========================================

$directories = @(
    "app",
    "app/api",
    "app/ingestion",
    "app/embeddings",
    "app/vector_store",
    "app/retrieval",
    "app/llm",
    "app/compliance",
    "app/compliance/rules",
    "app/security_scanning",
    "app/ai_governance",
    "app/reporting",
    "ui",
    "ui/pages",
    "data",
    "data/evidence",
    "data/controls",
    "data/assessments",
    "data/chroma_db",
    "config",
    "tests",
    "reports"
)

# Create directories
foreach ($directory in $directories) {
    New-Item -ItemType Directory -Force -Path $directory | Out-Null
}

# Python files
$pythonFiles = @(
    "app/main.py",
    "app/config.py",

    "app/api/evidence.py",
    "app/api/assessment.py",
    "app/api/retrieval.py",
    "app/api/reports.py",

    "app/ingestion/file_scanner.py",
    "app/ingestion/document_loader.py",
    "app/ingestion/document_parser.py",
    "app/ingestion/chunker.py",
    "app/ingestion/metadata.py",

    "app/embeddings/embedding_service.py",
    "app/vector_store/chroma_store.py",

    "app/retrieval/retriever.py",
    "app/retrieval/prompt_builder.py",

    "app/llm/ollama_client.py",
    "app/llm/finding_generator.py",

    "app/compliance/control_catalog.py",
    "app/compliance/control_mapping.py",
    "app/compliance/assessment_engine.py",

    "app/compliance/rules/authentication_rules.py",
    "app/compliance/rules/authorization_rules.py",
    "app/compliance/rules/password_rules.py",
    "app/compliance/rules/transaction_rules.py",
    "app/compliance/rules/logging_rules.py",

    "app/security_scanning/semgrep_scanner.py",
    "app/security_scanning/dependency_scanner.py",

    "app/ai_governance/ai_risk_register.py",
    "app/ai_governance/ai_evaluation.py",

    "app/reporting/report_generator.py",
    "app/reporting/pdf_exporter.py",

    "ui/dashboard.py",
    "ui/pages/evidence.py",
    "ui/pages/control_assessment.py",
    "ui/pages/findings.py",
    "ui/pages/ai_risk_assessment.py",

    "tests/test_ingestion.py",
    "tests/test_retrieval.py",
    "tests/test_compliance.py",
    "tests/test_findings.py",
    "tests/test_ai_governance.py"
)

# Create Python files without overwriting existing files
foreach ($file in $pythonFiles) {
    if (!(Test-Path $file)) {
        New-Item -ItemType File -Path $file | Out-Null
    }
}

# Python package initialization files
$initFiles = @(
    "app/__init__.py",
    "app/api/__init__.py",
    "app/ingestion/__init__.py",
    "app/embeddings/__init__.py",
    "app/vector_store/__init__.py",
    "app/retrieval/__init__.py",
    "app/llm/__init__.py",
    "app/compliance/__init__.py",
    "app/compliance/rules/__init__.py",
    "app/security_scanning/__init__.py",
    "app/ai_governance/__init__.py",
    "app/reporting/__init__.py",
    "ui/__init__.py",
    "ui/pages/__init__.py",
    "tests/__init__.py"
)

foreach ($file in $initFiles) {
    if (!(Test-Path $file)) {
        New-Item -ItemType File -Path $file | Out-Null
    }
}

# Root-level configuration and documentation files
$rootFiles = @(
    ".env",
    ".env.example",
    ".gitignore",
    "README.md"
)

foreach ($file in $rootFiles) {
    if (!(Test-Path $file)) {
        New-Item -ItemType File -Path $file | Out-Null
    }
}

# Add environment variable template
@'
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3:8b

CHROMA_PERSIST_DIRECTORY=./data/chroma_db

EVIDENCE_DIRECTORY=./data/evidence
REPORT_DIRECTORY=./reports

LOG_LEVEL=INFO
'@ | Set-Content -Encoding utf8 .env.example

# Add Git ignore rules
@'
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.ruff_cache/

.env
*.log

data/chroma_db/
reports/*.pdf

.idea/
.vscode/
'@ | Set-Content -Encoding utf8 .gitignore

# Add initial README
@'
# CashTran Compliance AI Assistant

A local-first AI-powered compliance assessment assistant.

## Technology Stack

- Python 3.12
- FastAPI
- Streamlit
- LangChain
- Ollama
- ChromaDB
- HuggingFace Embeddings
- NIST SP 800-53 Rev. 5
- NIST AI RMF 1.0

## Setup

1. Install Python 3.12.
2. Install dependencies using uv.
3. Start Ollama.
4. Configure environment variables in .env.
5. Run the application.

## Project Status

Initial project structure created.
'@ | Set-Content -Encoding utf8 README.md

Write-Host ""
Write-Host "CashTran Compliance AI Assistant structure created!" -ForegroundColor Green
Write-Host "Directories: $($directories.Count)"
Write-Host "Python files: $($pythonFiles.Count + $initFiles.Count)"
Write-Host "Root configuration files: $($rootFiles.Count)"
