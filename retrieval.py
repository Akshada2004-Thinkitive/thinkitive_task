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

if __name__ == "__main__":

    query = input("Ask your question: ")

    results = retrieve(query)

    for i in range(len(results["documents"][0])):

        print("\nResult:", i + 1)

        print("PDF:", results["metadatas"][0][i]["PdfName"])

        print("Page:", results["metadatas"][0][i]["PageNumber"])

        print("Distance:", results["distances"][0][i])

        print("Content:", results["documents"][0][i])