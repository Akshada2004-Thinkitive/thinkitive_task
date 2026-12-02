import chromadb

# Create persistent database
client = chromadb.PersistentClient(path="./chroma_db")

# Create collection
collection = client.get_or_create_collection(
    name="pdf_documents"
)

def storeEmbeddings(embedded):

    if not embedded:
        print("No embeddings to store")
        return

    ids = []
    documents = []
    metadatas = []
    vectors = []

    for index, chunk in enumerate(embedded):

        ids.append(f"chunk_{index}")

        documents.append(chunk["text"])

        metadatas.append({
            "PdfName": chunk["PdfName"],
            "PageNumber": chunk["PageNumber"]
        })

        vectors.append(chunk["embedding"])

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=vectors
    )

    print("Total stored vectors:", collection.count())