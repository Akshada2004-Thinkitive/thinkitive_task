from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def embedding(chunks):

    if not chunks:
        return []

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(texts, show_progress_bar=True)

    for chunk, vector in zip(chunks, embeddings):
        chunk["embedding"] = vector.tolist()

    print("Embedding dimensions:", len(chunks[0]["embedding"]))

    return chunks
