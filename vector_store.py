
import json

import chromadb
from sentence_transformers import SentenceTransformer


# Configuration
CHUNKS_PATH = "data/processed_chunks.json"
DB_PATH = "chroma_db"
COLLECTION_NAME = "cci_knowledge_base"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


def create_vector_database():
    """
    Load processed chunks, generate embeddings,
    and store them in ChromaDB.
    """

    print("Step 1: Loading processed chunks...")

    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    print(f"Loaded {len(chunks)} chunks.")

    print("\nStep 2: Loading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL)

    print("Embedding model loaded.")

    print("\nStep 3: Generating embeddings...")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(texts).tolist()

    print(f"Generated {len(embeddings)} embeddings.")

    print("\nStep 4: Initializing ChromaDB...")

    client = chromadb.PersistentClient(path=DB_PATH)

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    print("ChromaDB collection ready.")

    print("\nStep 5: Storing chunks and embeddings...")

    ids = [chunk["chunk_id"] for chunk in chunks]

    documents = texts

    metadatas = [
        {
            **chunk["metadata"],
            "source": "cci_comprehensive_sample_report_60_pages.pdf"
        }
        for chunk in chunks
    ]

    # Remove old chunks before rebuilding the collection
    # Remove old chunks before rebuilding the collection
    existing_ids = collection.get()["ids"]

    if existing_ids:
        collection.delete(ids=existing_ids)

    print("Old chunks removed.")

    # Store the updated chunks and embeddings
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"Successfully stored {collection.count()} chunks.")

    print("\nVector database creation completed!")
    print("\nVector database creation completed!")


if __name__ == "__main__":
    create_vector_database()
