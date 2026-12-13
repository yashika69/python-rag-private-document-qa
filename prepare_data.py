
import json

from pdf_extractor import extract_text_from_pdf
from text_cleaner import clean_extracted_pages
from text_chunker import create_chunks


def prepare_document(pdf_path):
    """
    Complete data preparation pipeline:
    1. Extract PDF text
    2. Clean extracted text
    3. Create overlapping chunks
    """

    print("Step 1: Extracting PDF text...")

    pages = extract_text_from_pdf(pdf_path)

    print(f"Extracted {len(pages)} pages.")

    print("\nStep 2: Cleaning extracted text...")

    cleaned_pages = clean_extracted_pages(pages)

    print("Text cleaning completed.")

    print("\nStep 3: Creating overlapping chunks...")

    chunks = create_chunks(
        cleaned_pages,
        chunk_size=500,
        overlap=100
    )

    print(f"Created {len(chunks)} chunks.")

    return chunks


if __name__ == "__main__":

    pdf_path = "data/cci_comprehensive_sample_report_60_pages.pdf"

    output_path = "data/processed_chunks.json"

    # Run the complete pipeline
    chunks = prepare_document(pdf_path)

    # Save chunks into a JSON file
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=4, ensure_ascii=False)

    print(f"\nProcessed chunks saved to: {output_path}")
