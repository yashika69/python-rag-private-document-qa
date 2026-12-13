
import re


def clean_text(text):
    """
    Clean extracted PDF text while preserving meaningful information.
    """

    # Remove the repeated PDF footer
    text = text.replace(
        "Community Care Initiative — Fictional RAG Practice Corpus",
        ""
    )

    # Remove page labels such as "Page 1", "Page 2", etc.
    text = re.sub(r"\bPage\s+\d+\b", "", text)

    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove unnecessary spaces and tabs
    text = re.sub(r"[ \t]+", " ", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Restore rupee symbols affected by PDF font encoding
    text = re.sub(r"\bI(?=\d)", "₹", text)

    return text.strip()


def clean_extracted_pages(pages):
    """
    Clean text from all extracted PDF pages.
    Preserve page numbers as metadata.
    """

    cleaned_pages = []

    for page in pages:
        cleaned_pages.append({
            "page_number": page["page_number"],
            "text": clean_text(page["text"])
        })

    return cleaned_pages


if __name__ == "__main__":
    from pdf_extractor import extract_text_from_pdf

    pdf_path = "data/cci_comprehensive_sample_report_60_pages.pdf"

    pages = extract_text_from_pdf(pdf_path)
    cleaned_pages = clean_extracted_pages(pages)

    print(f"Total pages cleaned: {len(cleaned_pages)}")

    original_length = len(pages[0]["text"])
    cleaned_length = len(cleaned_pages[0]["text"])

    print(f"\nOriginal first-page characters: {original_length}")
    print(f"Cleaned first-page characters: {cleaned_length}")

    print("\nCleaned first-page content:\n")
    print(cleaned_pages[0]["text"])
