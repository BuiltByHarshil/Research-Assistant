class Retriever:
    def __init__(self, embedding_model, vector_store):
        self.embedding_model = embedding_model
        self.vector_store = vector_store

    def retrieve(self, query, n_results=5):
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        query_embedding = self.embedding_model.encode([query])[0]

        results = self.vector_store.search(
            query_embedding=query_embedding,
            n_results=n_results
        )

        retrieved_chunks = []

        if not results or not results.get("documents"):
            return retrieved_chunks

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]

        for document, metadata, distance in zip(
            documents, metadatas, distances
        ):
            retrieved_chunks.append({
                "text": document,
                "document_id": metadata["document_id"],
                "page_number": metadata["page_number"],
                "distance": distance
            })

        return retrieved_chunks