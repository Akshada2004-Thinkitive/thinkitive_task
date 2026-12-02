
def chunkingText(documents):

    chunk = []
    chunk_size = 500
    overlap = 50

    for document in documents:

        text = document["text"]

        if not text.strip():
            continue

        word = text.split()
        start = 0

        while start < len(word):

            end = start + chunk_size

            chunk_word = word[start:end]

            chunk_text = " ".join(chunk_word)

            chunk.append({
                "PageNumber": document["page"],
                "PdfName": document["source"],
                "text": chunk_text
            })

            start = end - overlap

    return chunk

