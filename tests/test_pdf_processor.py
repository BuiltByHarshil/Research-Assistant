import fitz
import pytest

from src.pdf_processor import extract_pdf


def create_test_pdf():
    document = fitz.open()

    page1 = document.new_page()
    page1.insert_text((72, 72), "Research Assistant AI")

    page2 = document.new_page()
    page2.insert_text((72, 72), "PDF extraction test")

    pdf_bytes = document.tobytes()
    document.close()

    return pdf_bytes


def test_extract_pdf_pages():
    pdf_bytes = create_test_pdf()

    pages = extract_pdf(pdf_bytes)

    assert len(pages) == 2
    assert pages[0]["page_number"] == 1
    assert "Research Assistant AI" in pages[0]["text"]
    assert pages[1]["page_number"] == 2


def test_extract_pdf_rejects_invalid_source():
    with pytest.raises(TypeError):
        extract_pdf(123)