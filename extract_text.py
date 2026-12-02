import pymupdf
import os
from chunking import chunkingText
from embedding import embedding
from vectore_store import storeEmbeddings



# //extract text from documents
def extractText(folder_path):
    documents=[]
    for filename in os.listdir(folder_path):
        if (filename.endswith(".pdf")):
            pdf_path=os.path.join(folder_path,filename)

            doc=pymupdf.open(pdf_path)

            for page_number , page in enumerate(doc,start=1):
                text=page.get_text()
                documents.append({
                    "page":page_number,
                    "text":text,
                    "source":filename
                })
            doc.close()
    return documents


folder_path=r"C:\Users\Administrator\Desktop\python\data\documents"
documents=embedding(chunkingText(extractText(folder_path)))
# print(documents)
   

# extractText(folder_path)
# print("Total chunks:", len(documents))
# print("PDF:", documents[0]["PdfName"])
# print("Page:", documents[0]["PageNumber"])
# print("Text:", documents[0]["text"])
# print("Vector dimensions:", len(documents[0]["embedding"]))
storeEmbeddings(documents)