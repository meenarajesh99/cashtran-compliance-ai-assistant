
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_document(
    text: str,
    chunk_size: int = 1000,
    chunk_overlap: int = 150,
) -> list[str]:
    """
    Split document text into smaller chunks.

    Args:
        text: Extracted document text.
        chunk_size: Maximum target chunk size in characters.
        chunk_overlap: Number of overlapping characters.

    Returns:
        List of text chunks.
    """

    if not text or not text.strip():
        return []

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be non-negative "
            "and smaller than chunk_size"
        )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=[
            "\n\n",
            "\n",
            " ",
            "",
        ],
        length_function=len,
    )

    return splitter.split_text(text)


def chunk_document(
    document: dict,
    chunk_size: int = 1000,
    chunk_overlap: int = 150,
) -> list[dict]:
    """
    Split a document while preserving its evidence metadata.
    """

    chunks = split_document(
        document["content"],
        chunk_size,
        chunk_overlap,
    )

    return [
        {
            "content": chunk,
            "metadata": {
                **document.get("metadata", {}),
                "chunk_index": index,
                "total_chunks": len(chunks),
            },
        }
        for index, chunk in enumerate(chunks)
    ]
