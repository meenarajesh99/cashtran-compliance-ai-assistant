
from app.ingestion.chunker import (
    split_document,
    chunk_document,
)


def test_split_document():

    text = "CashTran authentication implementation. " * 100

    chunks = split_document(
        text,
        chunk_size=500,
        chunk_overlap=50,
    )

    assert len(chunks) > 1
    assert all(len(chunk) <= 500 for chunk in chunks)


def test_empty_document():

    assert split_document("") == []


def test_chunk_document_preserves_metadata():

    document = {
        "content": "Authentication logic. " * 100,
        "metadata": {
            "source_file": "AuthService.java",
            "category": "source_code",
        },
    }

    chunks = chunk_document(
        document,
        chunk_size=200,
        chunk_overlap=30,
    )

    assert len(chunks) > 1

    assert chunks[0]["metadata"]["source_file"] == (
        "AuthService.java"
    )

    assert chunks[0]["metadata"]["category"] == "source_code"

    assert chunks[0]["metadata"]["chunk_index"] == 0
