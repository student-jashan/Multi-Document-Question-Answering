import chromadb
import os
import uuid

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHROMA_DIR = os.path.join(BASE_DIR, "..", "data", "chroma_db")

client = chromadb.PersistentClient(path=CHROMA_DIR)

collection = client.get_or_create_collection(name="pdf_collection")

def store_chunks(chunks):
    ids = [str(uuid.uuid4()) for _ in range(len(chunks))]
    collection.add(ids=ids, documents=chunks)

def retrieve_chunks(question, n_results=3):
    results = collection.query(
        query_texts=[question],
        n_results=n_results,
        include=["documents", "distances"]
    )

    docs = results["documents"][0]
    distances = results["distances"][0]

    if not docs or distances[0] > 1.5:
        return None

    return docs