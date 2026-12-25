from src.embeddings import EmbeddingModel


def test_embedding_output_shape():
    model = EmbeddingModel()

    embeddings = model.encode([
        "Retrieval augmented generation",
        "Artificial intelligence research"
    ])

    assert embeddings.shape == (2, 384)


def test_empty_input():
    model = EmbeddingModel()

    embeddings = model.encode([])

    assert embeddings == []