
from retriever import retrieve_relevant_chunks
from gemini_service import generate_response


def answer_question(question):
    """
    Retrieve relevant document chunks and generate
    an answer using Gemini based only on those chunks.
    """

    print("\nSearching the knowledge base...")

    # Step 1: Retrieve the top 3 relevant chunks
    chunks = retrieve_relevant_chunks(question, top_k=3)
    if not chunks:
        return {
            "answer": "The document does not contain enough information to answer this question.",
            "sources": []
        }

    # Step 2: Prepare the retrieved context
    context_parts = []

    for chunk in chunks:
        page_start = chunk["metadata"]["page_start"]
        page_end = chunk["metadata"]["page_end"]

        context_parts.append(
            f"Source: Pages {page_start}-{page_end}\n"
            f"Content: {chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    # Step 3: Create a grounded prompt
    prompt = f"""
You are a document-based question-answering assistant.

Answer the user's question using ONLY the information
provided in the context below.

Rules:
1. Do not use outside knowledge.
2. Do not invent or assume missing information.
3. If the context does not contain enough information,
   clearly say that the document does not provide enough
   information to answer.
4. Keep the answer clear and concise.
5. Mention the source page numbers supporting the answer.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    
    # Step 4: Generate the answer using Gemini
    print("Generating answer with Gemini...")

    try:
        answer = generate_response(prompt)
    except RuntimeError as error:
        return {
            "answer": f"Unable to generate an answer: {error}",
            "sources": []
        }

    # Step 5: Return answer and source information
    sources = [
        {
            "chunk_id": chunk["chunk_id"],
            "page_start": chunk["metadata"]["page_start"],
            "page_end": chunk["metadata"]["page_end"]
        }
        for chunk in chunks
    ]

    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    question = "How much money did CCI receive in donations and grants?"
    print("\nUser question:")
    print(question)

    result = answer_question(question)

    print("\n" + "=" * 60)
    print("GENERATED ANSWER")
    print("=" * 60)

    print(result["answer"])

    print("\nSOURCE INFORMATION:")

    for source in result["sources"]:
        print(
            f"{source['chunk_id']} | "
            f"Pages {source['page_start']}-{source['page_end']}"
        )
