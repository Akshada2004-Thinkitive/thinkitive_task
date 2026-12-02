import chromadb
from embedding import model

# Connect to existing vector database
client = chromadb.PersistentClient(path="./chroma_db")

# Access existing collection
collection = client.get_collection(name="pdf_documents")


def retrieve(query, top_k=3):

    # Convert user question into embedding
    query_embedding = model.encode(query)

    # Search similar vectors
    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    return results
