import pytest

from src.retriever import Retriever


class FakeEmbeddingModel:
    def encode(self, texts):
        return [[0.1, 0.2, 0.3]]


class FakeVectorStore:
    def search(self, query_embedding, n_results=5):
        return {
            "documents": [["Artificial intelligence research"]],
            "metadatas": [[
                {
                    "document_id": "paper_1",
                    "page_number": 3
                }
            ]],
            "distances": [[0.15]]
        }


def test_retrieve_returns_relevant_chunks():
    retriever = Retriever(
        FakeEmbeddingModel(),
        FakeVectorStore()
    )

    results = retriever.retrieve("What is artificial intelligence?")

    assert len(results) == 1
    assert results[0]["document_id"] == "paper_1"
    assert results[0]["page_number"] == 3
    assert "Artificial intelligence" in results[0]["text"]


def test_empty_query():
    retriever = Retriever(
        FakeEmbeddingModel(),
        FakeVectorStore()
    )

    with pytest.raises(ValueError):
        retriever.retrieve("")


def test_whitespace_query():
    retriever = Retriever(
        FakeEmbeddingModel(),
        FakeVectorStore()
    )

    with pytest.raises(ValueError):
        retriever.retrieve("   ")