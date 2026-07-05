from backend.file_loader import extract_text
from backend.chunker import create_chunks
from backend.vectordb import store_chunks


def ingest_file(file_path: str):
    """
    Unified ingestion pipeline for all file types:
    PDF, DOCX, PPTX, CSV, TXT
    """

    # 1. Extract text (handles all formats)
    text = extract_text(file_path)

    # 2. Validate extracted content
    if not text or not text.strip():
        raise ValueError(
            "No text extracted. File may be scanned, empty, or unsupported format."
        )

    # 3. Create chunks for embedding
    chunks = create_chunks(text)

    if not chunks:
        raise ValueError("Text too short to create chunks.")

    # 4. Store in vector database
    store_chunks(chunks)

    return f"Ingestion successful ({len(chunks)} chunks created)"