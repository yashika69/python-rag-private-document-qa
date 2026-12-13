import nltk


def create_chunks(pages, chunk_size=500, overlap=100):
    """
    Split cleaned PDF text into overlapping chunks
    while preserving complete sentences and page numbers.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be non-negative and smaller than chunk size.")

    sentences_with_pages = []

    # Split each page into sentences
    for page in pages:
        sentences = nltk.sent_tokenize(page["text"])

        for sentence in sentences:
            sentences_with_pages.append({
                "sentence": sentence,
                "page_number": page["page_number"],
                "word_count": len(sentence.split())
            })

    chunks = []
    start = 0

    while start < len(sentences_with_pages):

        end = start
        current_word_count = 0

        # Add complete sentences until the chunk reaches its target size
        while end < len(sentences_with_pages):

            sentence_words = sentences_with_pages[end]["word_count"]

            if current_word_count + sentence_words > chunk_size and end > start:
                break

            current_word_count += sentence_words
            end += 1

        chunk_sentences = sentences_with_pages[start:end]

        chunk_text = " ".join(
            item["sentence"] for item in chunk_sentences
        )

        chunks.append({
            "chunk_id": f"chunk_{len(chunks) + 1:03d}",
            "text": chunk_text,
            "metadata": {
                "page_start": chunk_sentences[0]["page_number"],
                "page_end": chunk_sentences[-1]["page_number"],
                "word_count": current_word_count
            }
        })

        if end >= len(sentences_with_pages):
            break

        # Move backwards to preserve approximately the requested overlap
        next_start = end
        overlap_words = 0

        while next_start > start and overlap_words < overlap:
            next_start -= 1
            overlap_words += sentences_with_pages[next_start]["word_count"]

        # Ensure the next chunk always makes progress
        if next_start <= start:
            next_start = start + 1

        start = next_start

    return chunks


if __name__ == "__main__":

    from pdf_extractor import extract_text_from_pdf
    from text_cleaner import clean_extracted_pages

    pdf_path = "data/cci_comprehensive_sample_report_60_pages.pdf"

    pages = extract_text_from_pdf(pdf_path)
    cleaned_pages = clean_extracted_pages(pages)

    chunks = create_chunks(
        cleaned_pages,
        chunk_size=500,
        overlap=100
    )

    print(f"Total pages: {len(cleaned_pages)}")
    print(f"Total chunks created: {len(chunks)}")

    print("\nFirst chunk:")
    print(chunks[0]["text"])

    print("\nFirst chunk metadata:")
    print(chunks[0]["metadata"])