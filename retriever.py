
import chromadb
from sentence_transformers import SentenceTransformer


# Configuration
DB_PATH = "chroma_db"
COLLECTION_NAME = "cci_knowledge_base"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


# Load the embedding model
print("Loading embedding model...")
model = SentenceTransformer(EMBEDDING_MODEL)

# Connect to the existing ChromaDB database
client = chromadb.PersistentClient(path=DB_PATH)

collection = client.get_collection(
    name=COLLECTION_NAME
)



def retrieve_relevant_chunks(query, top_k=3, max_distance=0.8):
    """
    Retrieve relevant chunks and filter out weak matches.
    Smaller cosine distance means greater similarity.
    """

    query_embedding = model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

    retrieved_chunks = []

    for i in range(len(results["ids"][0])):

        distance = results["distances"][0][i]

        if distance <= max_distance:
            retrieved_chunks.append({
                "chunk_id": results["ids"][0][i],
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "distance": distance
            })

    return retrieved_chunks



if __name__ == "__main__":

    question = "How much money did CCI receive in donations and grants?"

    print("\nUser question:")
    print(question)

    chunks = retrieve_relevant_chunks(question, top_k=3)

    print("\nTop 3 relevant chunks:\n")

    for chunk in chunks:
        print("-" * 60)
        print(f"Chunk ID: {chunk['chunk_id']}")
        print(
            f"Pages: {chunk['metadata']['page_start']}"
            f" - {chunk['metadata']['page_end']}"
        )
        print(f"Distance: {chunk['distance']:.4f}")
        print("\nChunk content:")
        print(chunk["text"])
        print()
