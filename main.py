from retrieval import retrieve

if __name__ == "__main__":

    query = input("Ask your question: ")

    results = retrieve(query)

    for i, text in enumerate(results["documents"][0]):

        metadata = results["metadatas"][0][i]

        print("\n----------------------------")
        print("Retrieved Chunk:", i + 1)
        print("PDF Name:", metadata["PdfName"])
        print("Page Number:", metadata["PageNumber"])
        print("Content:", text)