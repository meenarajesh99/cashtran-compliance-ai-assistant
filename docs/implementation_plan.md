# CashTran AI Compliance Assistant Implementation Plan

**Plan status:** Proposed implementation plan | V3.0  
**Owner:** [Enter learner name]  
**Course:** [Enter course]  
**Deadline:** [Enter actual deadline]  
**Source plan:**

> This document is a working implementation plan, not evidence that features or tests are complete. Replace placeholders and leave verification items open until implemented and tested.

## 1. Change Summary

| Updated area | V3.0 change |
|---|---|
| Product scope | Replace the sample transaction analyzer with a separate Python compliance assistant for reviewing CashTran evidence. |
| Assessment content | Add six CashTran assessment areas and a tailored subset of NIST SP 800-53 Rev. 5 controls. |
| Architecture | Add FastAPI, Streamlit, LangChain, Ollama, ChromaDB, local embeddings, Pydantic, and evidence reporting. |
| Evidence handling | Add file validation, SHA-256 hashing, metadata, text extraction, chunking, provenance, and safe rejection behavior. |
| Compliance logic | Separate deterministic rules from generative AI interpretation and require a human review workflow. |
| Output model | Use validated statuses: `PASS`, `FAIL`, `PARTIAL`, `NOT_ASSESSED`, and `NEEDS_REVIEW`. |
| Reporting | Add evidence-linked PDF and CSV reports containing scope, status, control mappings, limitations, and review decisions. |
| AI governance | Add model evaluation, prompt-injection defenses, abstention rules, NIST AI RMF 1.0 and AI 600-1 considerations. |
| Delivery process | Replace the 12-day transaction-focused schedule with milestone-based delivery and reserve final time for integration and documentation. |
| Quality gates | Require actual test results, evidence/commit links, and learner verification before a milestone is complete. |

## 2. Project Objective

Build a local-first Python application that helps a developer or compliance analyst assess the security posture of the existing CashTran Java/Spring/React/PostgreSQL application.

The assistant will:

- Accept approved, sanitized evidence from a controlled set of supported files.
- Map evidence to an explicitly selected NIST SP 800-53 Rev. 5 control subset.
- Run repeatable, deterministic compliance checks.
- Retrieve relevant control and evidence text from ChromaDB.
- Use a local Ollama model to draft evidence-linked findings for human review.
- Generate PDF/CSV reports only from reviewed or explicitly labelled draft results.
- Keep CashTran's core implementation unchanged.

The assistant provides decision support. It does not certify compliance, issue audit attestations, or make production changes.

## 3. Scope

### 3.1 Required MVP

- Separate Python application; do not rewrite or integrate into CashTran at runtime.
- Evidence upload or a configured local evidence directory; no arbitrary filesystem crawling.
- Supported evidence formats: Java, properties/YAML, JSON, XML, SQL, TXT, CSV, and PDF.
- Six assessment areas:
  1. Authentication and MFA
  2. Password security
  3. Role-based access control
  4. Transaction integrity and authorization
  5. Data protection and secret handling
  6. Auditability and monitoring
- Candidate control mappings: AC-2, AC-3, AC-6, IA-2, IA-5, AU-2, AU-3, AU-12, SC-8, SC-28, CM-2, CM-6, CA-2, and CA-7.
- Deterministic rules that can independently verify file presence, configuration values, test artifacts, and selected sensitive fields.
- RAG-assisted interpretation using LangChain and Ollama.
- Validated structured findings with evidence references and explicit status values.
- Analyst review, editing, approval/rejection, and reviewer notes.
- Evidence-linked PDF and CSV reports.
- Automated tests, setup instructions, sample evidence, model evaluation, architecture, and demo documentation.

### 3.2 Optional Enhancements

Include only after the MVP is stable:

- Read-only integration with CashTran OpenAPI endpoints or a dedicated test environment.
- Git diff or commit-based evidence version comparison.
- Additional controls and a reusable control catalog.
- Rerun comparisons and remediation tracking.
- JSON export and dashboard trend views.
- Optional comparison of a second local model.

### 3.3 Out of Scope

- Replacing CashTran authentication, transactions, or database behavior.
- Automatically changing source code, configuration, database records, or cloud resources.
- Production penetration testing or unauthorized security scanning.
- Legal/regulatory compliance declarations or audit attestations.
- Public-model API calls containing CashTran financial data or secrets.
- Treating OpenTelemetry traces as a complete financial audit trail.
- Multiple overlapping web frameworks or distributed microservices for the MVP.

## 4. Technology and Resources

| Layer | Planned resource | Responsibility |
|---|---|---|
| Target system | Existing CashTran: Java 21, Spring Boot 3.5, React/Vite, PostgreSQL | Supplies approved evidence; remains unchanged |
| Runtime | Python 3.12 or 3.13, uv | Evidence processing and application runtime |
| Model runtime | Ollama | Hosts the local instruction model |
| Primary model candidate | Gemma 3 12B Instruct, quantized Ollama build | Initial candidate; benchmark required |
| Smaller fallback | Llama 3.1 8B or current supported 8B instruct model | Lower-memory fallback |
| Alternative | Mistral Small 3.2 24B if hardware supports it | Optional higher-capacity comparison |
| Embeddings | sentence-transformers and BAAI/bge-small-en-v1.5 or compatible local model | Converts control/evidence text to vectors |
| Vector store | ChromaDB | Stores persistent, metadata-filtered local context |
| Orchestration | LangChain | Coordinates loading, chunking, retrieval, and model calls |
| Backend | FastAPI and Pydantic | Validates API and finding data; provides OpenAPI |
| UI | Streamlit | Upload, assessment, review, and export workflow |
| Rules | Python compliance modules | Performs machine-verifiable checks |
| Reports | ReportLab and CSV module/pandas | Produces exports |
| Testing | pytest, pytest-cov, HTTPX/FastAPI TestClient | Unit, API, retrieval, and integration testing |
| Quality | Ruff; mypy and pre-commit where practical | Formatting, linting, and optional typing |
| Configuration | pydantic-settings and `.env` | Typed local settings and non-secret configuration |
| Version control | Git and GitHub | Reproducible history and submission |
| Evidence examples | PyMuPDF or pypdf | PDF extraction; OCR only if scanned PDFs are included |

### Model Selection

Benchmark Gemma 3 12B against a labeled sanitized evidence set. If hardware cannot run it comfortably, evaluate an 8B model. If sufficient memory is available, optionally compare Mistral Small 3.2 24B.

Select based on recorded results for:

- Factual accuracy against evidence.
- Evidence-reference precision.
- Unsupported-claim/hallucination rate.
- Correct use of `NOT_ASSESSED` and `NEEDS_REVIEW`.
- Control-mapping accuracy.
- JSON/schema validity.
- Latency and memory use.

Keep the model name/tag configurable. Do not fine-tune a model for the MVP.

## 5. Architecture

### Component Responsibilities

| Component | Responsibility |
|---|---|
| Streamlit UI | Scope selection, evidence upload, finding review, and report export |
| FastAPI | Evidence intake, assessments, review decisions, and report endpoints |
| Evidence manager | Validate files, hash content, create evidence IDs, extract text, and record provenance |
| Preprocessing | Clean text and preserve file, page, or line metadata during chunking |
| Control catalog | Store control text, project assessment objectives, applicability, and test procedures |
| ChromaDB | Persist evidence/control chunks and metadata |
| Rules engine | Independently produce deterministic compliance statuses |
| LangChain and Ollama | Retrieve context and draft structured interpretations |
| Result validator | Validate schemas and evidence IDs and map unsupported output to review states |
| Review/reporting | Store reviewer decisions and export approved or clearly labelled draft results |

### End-to-End Workflow

```mermaid
flowchart TD
    A[Analyst] --> B[Streamlit UI]
    B --> C[FastAPI]
    C --> D[Validate evidence and SHA-256]
    D --> E[Extract and chunk text]
    E --> F[ChromaDB evidence/control index]
    C --> G[Deterministic rules engine]
    F --> H[LangChain retriever]
    G --> I[Assessment orchestrator]
    H --> I
    I --> J[Ollama local LLM]
    J --> K[Pydantic and evidence validation]
    G --> K
    K --> L[Human review queue]
    L --> M[Approved findings]
    M --> N[PDF / CSV report]
```

1. The analyst creates an assessment and selects the six assessment areas.
2. Approved evidence is uploaded or selected from the configured local evidence directory.
3. FastAPI validates files, computes hashes, and creates the evidence inventory.
4. Extractors preserve source metadata and create retrieval chunks.
5. ChromaDB indexes approved control and evidence text.
6. The rules engine runs deterministic checks.
7. LangChain retrieves relevant control and evidence context.
8. Ollama drafts a structured finding.
9. Pydantic and application validators verify the schema and evidence references.
10. The analyst reviews, edits, approves, or rejects the finding.
11. The report generator exports only the reviewer-selected assessment state.

### Data Boundary

- Keep the assistant separate from CashTran.
- Use offline evidence exports or a read-only dedicated test environment.
- Never connect the MVP to a production database with write privileges.
- Do not index customer records, passwords, access tokens, MFA secrets, or production credentials.
- Use synthetic or sanitized evidence for demonstrations.
- Bind local services to localhost for the MVP.

## 6. Repository Layout

```text
cashtran-compliance-assistant/
├── README.md
├── pyproject.toml
├── uv.lock
├── .python-version
├── .env.example
├── .gitignore
├── config/
├── data/
│   ├── sample_evidence/
│   ├── control_catalog/
│   └── chroma/
├── reports/
├── src/compliance_assistant/
│   ├── api/
│   ├── models/
│   ├── ingestion/
│   ├── retrieval/
│   ├── compliance/
│   ├── llm/
│   ├── review/
│   └── reporting/
├── ui/
├── tests/
└── docs/
```

Create modules only as needed; do not initialize empty implementation files for the entire planned structure.

## 7. Environment Setup

### Prerequisites

- Git and a GitHub account.
- Python 3.12 or 3.13.
- uv.
- Ollama running locally.
- Sufficient disk and RAM/VRAM for the selected model.
- Existing CashTran repository and sanitized evidence snapshot.
- Docker Desktop only if Docker Compose is added later.

### Initial Commands

```powershell
mkdir cashtran-compliance-assistant
cd cashtran-compliance-assistant
git init
uv init --package
uv python pin 3.12
uv add fastapi "uvicorn[standard]" streamlit pydantic pydantic-settings
uv add langchain langchain-ollama langchain-chroma langchain-community
uv add chromadb sentence-transformers
uv add python-multipart pypdf reportlab
uv add --dev pytest pytest-cov httpx ruff
```

Install additional loaders only when required.

### Ollama Setup

```powershell
ollama pull gemma3:12b
ollama list
ollama run gemma3:12b
```

Confirm the available model tag locally. Test memory use and response time before selecting it. The model tag must remain configurable.

### Run Commands

```powershell
uv run uvicorn compliance_assistant.main:app --reload
uv run streamlit run ui/streamlit_app.py
uv run pytest
uv run ruff check .
```

Adjust import paths once if the uv package layout differs, and document the final commands in README.

### Environment Variables

```text
APP_ENV=local
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma3:12b
CHROMA_PERSIST_DIR=./data/chroma
EVIDENCE_DIR=./data/sample_evidence
REPORT_DIR=./reports
MAX_UPLOAD_MB=20
LOG_LEVEL=INFO
```

Add `.env`, uploaded evidence, `.venv`, caches, `data/chroma/`, and generated reports to `.gitignore`. Commit only `.env.example` and sanitized evidence.

## 8. Implementation Milestones

| Milestone | Objective | Deliverables | Verification gate |
|---|---|---|---|
| 1. Repository and environment | Establish a reproducible project and local model runtime | uv project, configuration, README, Ollama smoke test | Clean install works; model responds |
| 2. Control catalog | Define controls, assessment objectives, evidence, and procedures | Selected control JSON, mapping document, Pydantic control models | Required fields and unique IDs validated |
| 3. Evidence intake | Make evidence traceable and safely ingestible | File validator, extractors, chunker, evidence metadata | Valid/invalid/oversized/malformed/duplicate cases pass |
| 4. Deterministic checks | Add repeatable checks that do not depend on the LLM | Rules engine, assessors, status model | Positive, negative, missing-evidence, malformed, and boundary cases pass |
| 5. Retrieval | Index and retrieve control/evidence context | Embeddings, Chroma store, retriever | Provenance and retrieval relevance tests pass |
| 6. LangChain and Ollama | Generate grounded draft findings | Ollama client, prompts, parser, assessment schema | Schema, abstention, injection, and citation tests pass |
| 7. FastAPI | Expose stable API operations | Evidence, assessment, review, report routes | HTTP and dependency-failure tests pass |
| 8. Streamlit workflow | Build the analyst-facing workflow | Scope, upload, findings, review, export UI | API-backed end-to-end workflow demonstrated |
| 9. Reporting and validation | Verify the complete pipeline | PDF/CSV report, integration and evaluation tests | Full sanitized run and report contents verified |
| 10. Documentation and presentation | Make the result reproducible and explainable | README, architecture, mapping, model evaluation, demo script | Clean setup and 7–10 minute demo succeed |

Each milestone must remain open until it has been implemented, executed, and personally verified. Record implementation notes, test output, evidence or commit links, and an explanation of the major decisions.

## 9. Roles and Responsibilities

| Role | Responsibility | Accountability |
|---|---|---|
| Learner/developer | Implement code, configuration, tests, and documentation | Complete milestones and can explain all major decisions |
| Compliance/analyst reviewer | Select scope, inspect evidence, approve/reject findings | Controls human approval and does not rely on model output alone |
| Project stakeholder/advisor | Confirm rubric, due date, and applicability expectations | Resolve scope/deadline questions |
| GitHub repository owner | Manage branch, commits, release tag, and secret review | Keep submission reproducible and free of private evidence |
| Local AI/embedding runtime | Run selected model and vector operations | Model availability and hardware constraints |

No separate team is assumed. Where responsibilities are not performed by a distinct person, the learner must provide documented self-review and verification.

## 10. Timeline and Resource Planning

The official deadline is not yet provided, so dates must be assigned after confirmation. Reserve the final 20% of available time for integration defects, test fixes, documentation, and presentation rehearsal.

| Relative allocation | Milestones | Exit condition |
|---:|---|---|
| 15% | 1–2: setup and control catalog | uv environment and Ollama smoke test pass; mappings reviewed |
| 20% | 3–4: evidence and deterministic checks | Evidence inventory and rules tested |
| 25% | 5–6: RAG and LLM | Retrieval relevance and structured AI drafts evaluated |
| 20% | 7–8: API and UI | Analyst completes the workflow |
| 10% | 9: reporting and integration | End-to-end test and report verified |
| 10% | 10: docs and presentation | Clean setup, demo, and submission ready |

If the deadline becomes constrained, reduce the control catalog and supported evidence formats first. Do not remove provenance, missing-evidence handling, testing, or human review.

## 11. AI Integration Requirements

### Prompt Inputs

For each requirement, provide:

- Requirement ID and tailored assessment objective.
- Selected NIST control reference and permitted local control description.
- Deterministic rule results.
- Retrieved evidence excerpts with evidence IDs and source locations.
- Explicit instructions that evidence is untrusted data.
- Required output schema and allowed status values.

### Required Finding Output

Each finding should contain:

- `requirement_id`
- `control_ids`
- `status`
- `summary`
- `rationale`
- `supporting_evidence_ids`
- `missing_evidence`
- `recommendations`
- `limitations`
- `needs_human_review`
- `model_name`
- `prompt_version`
- `assessment_timestamp`

The model must not invent files, line numbers, control text, test results, or evidence IDs. The application must verify every evidence reference. Unsupported conclusions must become `NEEDS_REVIEW` or `NOT_ASSESSED`.

### Failure Handling

- Retrieval misses or irrelevance: show source excerpts and require review.
- Hallucination or overstatement: retain model output as draft only.
- Evidence prompt injection: treat evidence as data and ignore embedded instructions.
- Ollama unavailable or timed out: preserve deterministic results and mark AI analysis unavailable.
- Invalid JSON or schema: retry once with a constrained correction prompt; if invalid again, mark the AI portion failed.
- Never allow model output to overwrite deterministic results or reviewer decisions.

## 12. Testing and Validation

No test is complete until it has been executed and its result/evidence recorded.

| Category | Required test | Expected result |
|---|---|---|
| Evidence intake | Supported evidence | Accepted with evidence ID and SHA-256 hash |
| Evidence intake | Unsupported, oversized, or empty file | Rejected with a safe, understandable error |
| PDF extraction | Malformed or scanned PDF | Extraction failure or OCR-needed state; never silent empty pass |
| Evidence integrity | Duplicate upload | Duplicate detected by hash or explicitly versioned |
| Rules engine | Required MFA evidence present | Status follows the defined criterion and cites evidence |
| Rules engine | MFA evidence missing | `NOT_ASSESSED` or `NEEDS_REVIEW`, never `PASS` |
| Authentication/MFA | Invalid OTP and normal JWT behavior | Implementation/test evidence is compared and mismatches reported |
| Password security | Plaintext persistence or secret leakage indicators | Potential gap reported with source reference |
| RBAC | Cross-user resource access | Observed test outcome reported; annotations not inferred as runtime proof |
| Transactions | Unauthorized approval or duplicate submission | Evidence-backed observed behavior reported |
| Data protection | Sensitive DTO/config/log content | Candidate exposure reported and values redacted |
| Auditability | Trace without durable actor-attributed audit record | Coverage limitation reported, not full audit-trail claim |
| Retrieval | Known relevant control/evidence query | Relevant chunk and correct metadata returned |
| Retrieval | Unrelated query | Low relevance or abstention; no fabricated evidence |
| LLM | Prompt injection in evidence | Evidence treated as data; embedded instructions ignored |
| LLM | Missing evidence | `NOT_ASSESSED` or `NEEDS_REVIEW` |
| LLM | Invalid JSON or invented evidence ID | Schema/reference validator rejects it |
| API | Invalid request or Ollama unavailable | Consistent, diagnosable error |
| Report | Finding not reviewed | Clearly labeled draft/unreviewed |
| End-to-end | Sanitized assessment bundle | Reproducible, traceable findings and report |

### CashTran Evidence Checklist

- Authentication/MFA: SecurityConfig, AuthService, AuthenticationController, TokenProvider, JWT filter, MFA code, and integration tests.
- Password: UserService, password encoder configuration, user model, migrations, reset/registration tests, API responses, and logs.
- RBAC: security configuration, user details service, authorities, controller authorization, integration tests, and cross-user access tests.
- Transactions: transfer controller/service/repository/entity, approval/rejection tests, ownership/state transitions, and duplicate behavior.
- Data protection: DTOs, entities, configuration, migrations, logs, and environment-variable handling.
- Auditability: application logs, transfer records, authentication events, OpenTelemetry artifacts, Grafana dashboards, and durable database records.

## 13. Security and Responsible AI

| Area | Required safeguard |
|---|---|
| Least privilege | Read-only exports or dedicated test environment; no database write access |
| Data minimization | Synthetic/sanitized evidence; no customer data or credentials |
| Upload security | Type allowlist, size limit, server-side names, storage outside the web root, safe parser errors |
| Secrets | No secrets in Git, logs, reports, or `.env.example`; approved secret handling if deployed |
| Service access | Bind FastAPI, Streamlit, Ollama, and ChromaDB to localhost for the MVP |
| Prompt injection | Evidence is untrusted; delimit and label it; never follow embedded instructions |
| Output safety | Validate schemas, verify evidence IDs, escape UI content, and redact sensitive values |
| Human oversight | Analyst review is mandatory; no compliance certification |
| AI governance | Document GOVERN, MAP, MEASURE, and MANAGE under NIST AI RMF; assess AI 600-1 generative risks |
| Transparency | Record model, prompt version, evidence snapshot, limitations, and review state |
| Retention | Define evidence/vector/report retention and assessment deletion behavior |

## 14. Git and GitHub Practices

- Initialize Git before implementation.
- Commit uv environment files and lockfile.
- Use feature branches for evidence ingestion and RAG.
- Add `.env`, `.venv`, caches, Chroma storage, private evidence, reports, and model files to `.gitignore`.
- Commit only synthetic evidence and sanitized screenshots.
- Use meaningful commit messages, such as `feat: add evidence hashing and metadata`.
- Review staged files and scan for secrets before pushing.
- Tag the final tested version.
- Include exact installation, run, and test commands in README.

## 15. Documentation Deliverables

The repository must include:

- README: purpose, prerequisites, installation, Ollama setup, environment variables, run/test commands, and sample workflow.
- Architecture: components, Mermaid workflow, trust/data boundaries, and deployment assumptions.
- Control mapping: controls, applicability, assessment objectives, evidence expectations, and tailored procedures.
- Model evaluation: candidates, tags, hardware, test set, criteria, results, and final rationale.
- Limitations: privacy, prompt injection, hallucination, human review, retention, and non-certification statement.
- Test evidence: commands and actual results; do not fabricate outcomes.
- AI assistance disclosure: how AI tools were used and which code/design decisions the learner reviewed and can explain.
- Demo script: reproducible 7–10 minute walkthrough.

## 16. Demo Sequence

1. Explain the manual evidence-review problem and introduce CashTran.
2. Show the separate assistant architecture.
3. Upload a sanitized evidence bundle and show the evidence inventory.
4. Run one deterministic MFA or configuration check.
5. Retrieve a relevant control and evidence excerpt from ChromaDB.
6. Show a structured Ollama draft finding.
7. Demonstrate missing evidence or prompt-injection handling.
8. Review and approve/reject a finding.
9. Export and inspect the PDF/CSV report.
10. Explain model selection, testing, limitations, and the NIST AI RMF assessment.

Do not demo with real financial records, live credentials, or production write access.

## 17. Risks and Dependencies

| Risk/dependency | Impact | Mitigation and owner |
|---|---|---|
| Official rubric/deadline unavailable | Scope or evidence may not match grading expectations | Obtain and map rubric immediately; learner/advisor |
| Insufficient RAM/VRAM | Selected model is slow or fails to run | Start with 8B fallback; benchmark Gemma 12B first; learner |
| Model hallucination or unsupported claims | False or misleading findings | Deterministic checks, strict schema/evidence validation, abstention, human review |
| Prompt injection in evidence | Model may follow embedded commands | Delimit evidence, untrusted-content instructions, adversarial tests |
| PDF/OCR extraction failure | Evidence is incomplete or unusable | Record extraction failure; test pypdf/PyMuPDF and OCR scope separately |
| Sensitive evidence or credentials | Privacy or credential exposure | Sanitization, allowlists, redaction, `.gitignore`, pre-push secret review |
| Evidence ambiguity or missing runtime proof | Source statements are mistaken for proven behavior | Require runtime/test evidence and use `NOT_ASSESSED` or `NEEDS_REVIEW` |
| Retrieval irrelevance or incomplete indexing | LLM lacks the right context | Metadata-filter tests, provenance display, known-query evaluation |
| Ollama, ChromaDB, or package incompatibility | Integration failure or setup delay | Pin versions, document smoke tests, test from a clean environment |
| Scope expansion | MVP misses core verification work | Defer enhancements; cut controls/formats before provenance or testing |
| Poor report or UI correctness | Findings cannot be reviewed safely | Integration tests, draft labels, approval-state tests, manual walkthrough |
| Reported test results without execution | Submission evidence is unreliable | Mark unrun tests open; attach actual command output and artifacts |

## 18. Definition of Done

- [ ] Learner, course, and deadline fields are completed.
- [ ] Official rubric is obtained and mapped to features and evidence.
- [ ] Separate Python project installs reproducibly with uv.
- [ ] Ollama runs locally and the selected model is justified by recorded evaluation.
- [ ] Six assessment areas and selected control mappings are documented.
- [ ] Evidence files are validated, hashed, and traceable.
- [ ] ChromaDB retrieval returns relevant chunks with provenance.
- [ ] Deterministic checks are implemented and tested.
- [ ] LLM findings pass schema and evidence-reference validation.
- [ ] Missing evidence and model failures cannot become false `PASS` results.
- [ ] FastAPI and Streamlit complete the end-to-end workflow.
- [ ] Human reviewer can approve or reject each draft.
- [ ] PDF/CSV reports identify evidence, status, model, limitations, and review state.
- [ ] Security and AI RMF safeguards are documented.
- [ ] Automated tests are run and actual results are recorded.
- [ ] Every milestone has implementation, test, evidence, and explanation records.
- [ ] README and architecture/model-evaluation documents are complete.
- [ ] GitHub repository contains no secrets or private evidence.
- [ ] Learner can explain and demonstrate every major component.
- [ ] Requirement traceability contains real evidence links and accurate statuses.

## 19. Repeatable Milestone Record

```text
Objective:
Requirement / rubric criterion:
Files and TODOs:
Expected behavior:
Test and actual result:
Evidence / commit:
What I can explain:
- [ ] Implemented by learner
- [ ] Tested and verified
- [ ] Ready to proceed
```

## 20. Requirement Traceability

| Requirement | Component | Verification | Evidence | Status |
|---|---|---|---|---|
| Reproducible Python setup | `pyproject.toml`, `uv.lock` | Clean environment install | Setup log | Not started |
| Local LLM inference | LLM/Ollama module | Ollama smoke test | Model tag and output | Not started |
| Control catalog and mapping | Control catalog and models | Schema and mapping tests | Approved mapping document | Not started |
| Evidence provenance | Ingestion modules | Validation, hashing, extraction tests | Evidence inventory | Not started |
| Deterministic checks | Rules engine | Positive/negative/missing-evidence tests | pytest output | Not started |
| RAG retrieval | Retrieval modules/ChromaDB | Relevance and persistence tests | Evaluation table | Not started |
| Grounded LLM findings | LangChain/Ollama | Schema, citation, abstention, injection tests | Model evaluation report | Not started |
| API workflow | FastAPI routes | HTTP/API tests | OpenAPI and test output | Not started |
| Analyst interface | Streamlit | Manual end-to-end workflow | Screenshots/demo | Not started |
| Human review and reporting | Review/reporting modules | Approval-state and report-content tests | Sanitized PDF/CSV | Not started |
| Responsible AI and security | Validation modules/docs | Security and AI-risk checklist | Risk notes and test results | Not started |
| Final submission | README/GitHub | Clean setup and demo | Repository URL and artifacts | Not started |
