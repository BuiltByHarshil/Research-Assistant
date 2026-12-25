import chromadb


class VectorStore:
    def __init__(self, collection_name="research_documents"):
        self.client = chromadb.PersistentClient(
            path="data/chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, chunks, embeddings, document_id):
        if not chunks:
            return

        ids = [
            f"{document_id}_{index}"
            for index in range(len(chunks))
        ]

        documents = [chunk["text"] for chunk in chunks]

        metadatas = [
            {
                "document_id": document_id,
                "page_number": chunk["page_number"]
            }
            for chunk in chunks
        ]

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings.tolist(),
            metadatas=metadatas
        )

    def search(self, query_embedding, n_results=5):
        if self.collection.count() == 0:
            return []

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=min(n_results, self.collection.count())
        )

        return results