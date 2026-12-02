# AI-Powered PDF Knowledge Assistant (RAG)

## 1. Project Overview

The AI-Powered PDF Knowledge Assistant is a Python-based application that uses Retrieval-Augmented Generation (RAG) to answer questions from a collection of PDF documents.

The application processes PDF files, extracts their text, divides the extracted content into smaller chunks, generates numerical embeddings, and stores those embeddings in a vector database.

The goal is to retrieve relevant information from the provided documents and generate answers supported by the original document content, including PDF names and page numbers as citations.

## 2. Technologies and Libraries Used

| Technology / Library | Purpose |
|---|---|
| Python | Main programming language |
| PyMuPDF (`pymupdf`) | Extracting text from PDF documents |
| `os` module | Accessing folders and handling PDF file paths |
| Sentence Transformers | Generating text embeddings |
| `all-MiniLM-L6-v2` | Embedding model, if this is the model used in your implementation |
| ChromaDB | Storing and managing vector embeddings |
| NumPy | Handling numerical embedding data, if used |

## 3. Project Workflow

### Step 1: PDF Text Extraction

Used PyMuPDF to read multiple PDF documents from a local folder.

- Accessed PDF files using the Python `os` module.
- Opened PDF documents using `pymupdf.open()`.
- Extracted text from individual pages using `page.get_text()`.
- Used `enumerate()` to maintain page numbers.
- Stored extracted text along with the original PDF filename and page number.

Each extracted page is represented using a Python dictionary containing:

- `page`: PDF page number.
- `text`: Extracted text from the page.
- `source`: Original PDF filename.

### Step 2: Text Chunking

Divided the extracted text into smaller chunks to make document processing and semantic retrieval easier.

- Used Python lists and dictionaries to manage extracted content.
- Applied a chunking strategy with a chunk size of 500 words and an overlap of 50 words, if using the implementation discussed.
- Overlapping chunks help preserve context between consecutive chunks.
- Preserved the original PDF filename and page number in the chunk metadata.

Each chunk contains its text and source information.

### Step 3: Embedding Generation

Used an embedding model to convert text chunks into numerical vector representations.

- Loaded the embedding model.
- Passed the text content of each chunk to the model.
- Generated numerical vectors representing the semantic meaning of the text.
- Kept the original text and metadata associated with each embedding.

Embeddings allow the system to identify semantically related content rather than relying only on exact keyword matches.

### Step 4: Vector Database Storage

Stored the generated embeddings in a vector database using ChromaDB.

The stored information includes:

- Unique chunk ID.
- Original chunk text.
- Numerical embedding vector.
- PDF filename.
- PDF page number.

This makes it possible to retrieve relevant document chunks later using semantic similarity.

## 4. Project Structure

```text
AI-PDF-Knowledge-Assistant/
│
├── data/
│   └── documents/
│       ├── document1.pdf
│       ├── document2.pdf
│       └── document3.pdf
│
├── extract.py
├── chunking.py
├── embedding.py
├── vector_store.py
│
├── requirements.txt
├── .env.example
└── README.md
```

*Update the filenames above to match your actual project files.*

## 5. Python Concepts Used

- Variables and data types
- Lists and dictionaries
- For loops and conditional statements
- Functions
- String manipulation
- File and folder handling
- List of dictionaries
- Modules and imports
- Working with external Python libraries

## 6. Installation and Setup

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install pymupdf sentence-transformers chromadb
```

Add other dependencies only if they are used in your implementation.

## 7. Current Development Status

- [x] PDF text extraction
- [x] Text chunking
- [x] Embedding generation
- [x] Vector database storage
- [ ] User query processing
- [ ] Semantic retrieval
- [ ] LLM-based answer generation
- [ ] PDF name and page number citations
- [ ] Handling unanswerable questions
- [ ] Evaluation and testing

## 8. Expected Final Output

When completed, the application will accept a user's question, retrieve the most relevant chunks from the vector database, and generate an answer based on the retrieved document content.

Every factual answer should include supporting source information, such as the PDF filename and page number. If the provided documents do not contain sufficient information, the application should clearly indicate that it cannot answer the question from the available documents.

## 9. Limitations

1. Text extraction may not work properly for scanned PDFs without OCR.
2. Retrieval and answer quality depend on chunking, embedding quality, document content, and the language model.
