import pytest

from src.text_chunker import chunk_pages


def test_chunk_pages():
    pages = [
        {
            "page_number": 1,
            "text": " ".join(["research"] * 1200)
        }
    ]

    chunks = chunk_pages(pages, chunk_size=500, overlap=100)

    assert len(chunks) == 3
    assert all(chunk["page_number"] == 1 for chunk in chunks)
    assert len(chunks[0]["text"].split()) == 500


def test_chunk_overlap():
    pages = [
        {
            "page_number": 1,
            "text": " ".join(["word"] * 600)
        }
    ]

    chunks = chunk_pages(pages, chunk_size=500, overlap=100)

    first_words = chunks[0]["text"].split()
    second_words = chunks[1]["text"].split()

    assert first_words[-100:] == second_words[:100]


def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        chunk_pages([], chunk_size=0)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_pages([], chunk_size=100, overlap=100)