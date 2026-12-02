# AI-Powered PDF Knowledge Assistant (RAG)

## 1. Project Overview

The AI-Powered PDF Knowledge Assistant is a Python-based application that uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from a collection of PDF documents.

The system extracts text from PDF files, divides the extracted content into smaller chunks, converts chunks into numerical embeddings, and stores them in a vector database.

When a user submits a query, the system generates an embedding for the query and searches the vector database to retrieve relevant document chunks.

The final goal is to generate accurate, document-grounded answers with PDF filenames and page numbers as citations.

## 2. Technologies and Libraries Used

| Technology / Library | Purpose |
|---|---|
| Python | Main programming language |
| PyMuPDF (`pymupdf`) | Extracting text from PDF documents |
| `os` module | File and folder handling |
| Sentence Transformers | Generating text embeddings |
| `all-MiniLM-L6-v2` | Embedding model, if used |
| ChromaDB | Vector database for storing and retrieving embeddings |

## 3. Project Workflow

### Step 1: PDF Text Extraction

Used PyMuPDF to extract text from multiple PDF documents.

- Accessed PDF files using the `os` module.
- Opened PDF documents using `pymupdf.open()`.
- Extracted text from individual pages using `page.get_text()`.
- Used `enumerate()` to maintain page numbers.
- Stored extracted text, page numbers, and PDF filenames in a list of dictionaries.

Each document record contains:
- `page`: PDF page number.
- `text`: Extracted page text.
- `source`: Original PDF filename.

### Step 2: Text Chunking

Divided extracted text into smaller chunks to improve retrieval.

- Used Python lists and dictionaries to manage document chunks.
- Used a chunk size of 500 words and an overlap of 50 words.
- Overlapping chunks help preserve context between consecutive chunks.
- Preserved the original PDF filename and page number in chunk metadata.

### Step 3: Embedding Generation

Converted text chunks into numerical vector representations using an embedding model.

- Loaded the Sentence Transformers embedding model.
- Passed chunk text to the model.
- Generated numerical embeddings representing the semantic meaning of each chunk.
- Kept the original text and metadata associated with the embeddings.

### Step 4: Vector Database Storage

Stored generated embeddings and their associated information in ChromaDB.

Stored information includes:
- Unique chunk ID.
- Original chunk text.
- Numerical embedding vector.
- PDF filename.
- PDF page number.

This allows the application to search document content using vector similarity.

### Step 5: Retrieval

Implemented semantic retrieval to find document chunks relevant to a user's question.

- Accepts a user query.
- Converts the query into an embedding using the same embedding model.
- Searches the vector database for semantically similar document chunks.
- Retrieves the most relevant chunks based on vector similarity.
- Returns the matching text along with its source PDF filename and page number.

The retrieved chunks will be used as context for the answer-generation stage.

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
├── retrieval.py
│
├── requirements.txt
├── .env.example
└── README.md
```

*Update the filenames and folder structure according to your actual project.*

## 5. Python Concepts Used

- Variables and data types
- Lists and dictionaries
- Loops and conditional statements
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

## 7. Current Development Status

- [x] PDF text extraction
- [x] Text chunking
- [x] Embedding generation
- [x] Vector database storage
- [x] Semantic retrieval
- [ ] LLM-based answer generation
- [ ] PDF filename and page number citations in generated answers
- [ ] Handling unanswerable questions
- [ ] Evaluation and testing

## 8. Expected Final Output

The completed application will accept questions from users and retrieve relevant information from the provided PDF documents.

It will generate answers using retrieved document context and provide supporting PDF filenames and page numbers.

If the documents do not contain sufficient information to answer a question, the assistant should clearly indicate that the answer is not available in the provided documents.

## 9. Limitations

1. Scanned PDFs may require OCR because normal text extraction may not detect their content.
2. Retrieval quality depends on document quality, chunk size, embedding quality, and retrieval configuration.
3. Generated answers may require additional validation to ensure that every factual claim is supported by retrieved content.