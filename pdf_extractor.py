import pymupdf


def extract_text_from_pdf(pdf_path):
    """
    Extract text from every page of a PDF document.
    """

    extracted_pages = []

    # Open the PDF document
    pdf_document = pymupdf.open(pdf_path)

    # Extract text page by page
    for page_number, page in enumerate(pdf_document, start=1):
        page_text = page.get_text()

        extracted_pages.append({
            "page_number": page_number,
            "text": page_text
        })

    pdf_document.close()

    return extracted_pages


if __name__ == "__main__":
    pdf_path = "data/cci_comprehensive_sample_report_60_pages.pdf"

    pages = extract_text_from_pdf(pdf_path)

    print(f"Total pages extracted: {len(pages)}")
    print("\nFirst page content:\n")
    print(pages[0]["text"])