from pathlib import Path
from typing import BinaryIO, Union

import fitz


PDFSource = Union[str, Path, bytes, bytearray, BinaryIO]


def extract_pdf(source: PDFSource) -> list[dict]:
    """
    Extract text from a PDF while preserving page numbers.

    Args:
        source: PDF file path, bytes, or a file-like object.

    Returns:
        A list of dictionaries containing page numbers and extracted text.
    """

    if isinstance(source, (str, Path)):
        document = fitz.open(source)

    elif isinstance(source, (bytes, bytearray)):
        document = fitz.open(stream=source, filetype="pdf")

    elif hasattr(source, "read"):
        document = fitz.open(
            stream=source.read(),
            filetype="pdf"
        )

    else:
        raise TypeError("Unsupported PDF source type.")

    pages = []

    try:
        if document.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")

        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text").strip()

            if text:
                pages.append({
                    "page_number": page_number,
                    "text": text
                })

    finally:
        document.close()

    if not pages:
        raise ValueError(
            "No extractable text found. The PDF may contain scanned images."
        )

    return pages