# FinQuery — Multilingual Financial RAG Assistant

FinQuery is a multilingual financial question-answering assistant built using **Retrieval-Augmented Generation (RAG)**. It enables users to query financial reports in French, English, and Arabic, retrieve relevant information, and generate answers grounded in source documents.

The project combines document processing, multilingual semantic search, cross-encoder reranking, and local Large Language Model inference to make financial information easier to access and understand.

## Overview

Financial reports often contain hundreds of pages of complex information, making it difficult to find specific figures and financial indicators efficiently.

FinQuery addresses this challenge through a RAG-based architecture that retrieves relevant passages from financial documents and generates context-aware answers supported by document sources.

The current corpus includes financial reports from Tunisian banking institutions:

- BIAT — Annual Report 2025
- BCT — Annual Report 2025
- BIAT — Financial Statements 2025

## Key Features

- **Multilingual Question Answering:** Ask questions in French, English, or Arabic.
- **PDF Document Processing:** Extracts text from financial PDF reports.
- **OCR Integration:** Uses Tesseract OCR to process scanned or image-based pages.
- **Semantic Search:** Retrieves relevant passages using multilingual embeddings.
- **Cross-Encoder Reranking:** Improves retrieval relevance by reranking candidate passages.
- **Local LLM Inference:** Generates answers using Gemma 3 through Ollama.
- **Source Attribution:** Identifies the source document and page associated with retrieved information.
- **Modular Architecture:** Separates document ingestion, retrieval, reranking, generation, and user interaction.

## Architecture

FinQuery follows a modular Retrieval-Augmented Generation architecture composed of four main stages:

1. Document ingestion and indexing
2. Semantic retrieval and reranking
3. Context-grounded answer generation
4. User interaction through Streamlit

\<p align="center">
&#x20; \<img src="assets/architecture.png" alt="FinQuery System Architecture" width="100%">
\</p>

## RAG Pipeline

| Stage              | Description                                                     |
| ------------------ | --------------------------------------------------------------- |
| Document Loading   | Loads financial PDF documents.                                  |
| Text Extraction    | Extracts PDF text using PyMuPDF and applies OCR when necessary. |
| Text Cleaning      | Normalizes extracted content and removes unwanted characters.   |
| Chunking           | Splits documents into overlapping text segments.                |
| Embedding          | Generates multilingual vector representations.                  |
| Vector Storage     | Stores embeddings and metadata in ChromaDB.                     |
| Retrieval          | Retrieves candidate passages using semantic similarity.         |
| Reranking          | Reorders candidates using a cross-encoder model.                |
| Generation         | Uses Gemma 3 to generate context-grounded answers.              |
| Source Attribution | Provides document and page references.                          |

## Technology Stack

| Component            | Technology                      |
| -------------------- | ------------------------------- |
| Programming Language | Python                          |
| PDF Processing       | PyMuPDF                         |
| OCR                  | Tesseract OCR                   |
| RAG Components       | LangChain                       |
| Embedding Model      | `intfloat/multilingual-e5-base` |
| Vector Database      | ChromaDB                        |
| Reranker             | `BAAI/bge-reranker-v2-m3`       |
| Large Language Model | Gemma 3 4B                      |
| Local LLM Runtime    | Ollama                          |
| User Interface       | Streamlit                       |

## Project Structure

```text
FinQuery/
│
├── data/
│   ├── raw/
│   │   ├── public/
│   │   └── synthetic/
│   │
│   └── processed/
│       └── chroma_db/
│
├── evaluation/
│   ├── check_pages.py
│   └── test_retriever.py
│
├── src/
│   ├── document_loader.py
│   ├── generator.py
│   └── reranker.py
│
├── assets/
│   └── architecture.png
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/HadilBousnina/FinQuery.git
cd FinQuery
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama:

[https://ollama.com/](https://ollama.com/)

Pull the model:

```bash
ollama pull gemma3:4b
```

Make sure Ollama is running before launching the application.

### 5. Configure Tesseract OCR

Install Tesseract OCR and ensure that the French language data (`fra`) is available.

Configure the executable path according to your operating system.

## Running FinQuery

### 1. Prepare the documents

Place the financial PDF documents in:

```text
data/raw/public/
```

### 2. Run document ingestion

```bash
python -m src.document_loader
```

### 3. Launch the application

```bash
streamlit run app.py
```

Open the local URL displayed by Streamlit in your browser.

## Evaluation

The project includes evaluation utilities for inspecting extracted document pages and testing retrieval performance.

Run the page inspection utility:

```bash
python -m evaluation.check_pages
```

Run the retrieval evaluation:

```bash
python -m evaluation.test_retriever
```

Retrieval quality is particularly important in financial applications, where retrieving a similar but incorrect financial indicator can lead to misleading answers.

## Future Improvements

Potential extensions include:

- Query translation and normalization to improve cross-language retrieval.
- Hybrid search combining semantic and keyword-based retrieval.
- Retrieval evaluation using Recall\@K, Precision\@K, and MRR.
- Improved answer evaluation and hallucination detection.
- Support for additional financial document formats.
- Conversational memory and follow-up question handling.
- Application deployment and containerization using Docker.

## Author

**Hadil Bousnina**

Final-year Artificial Intelligence Engineering Student — ENSI

GitHub: [HadilBousnina](https://github.com/HadilBousnina)

---

*FinQuery — Making financial information easier to retrieve, understand, and explore.*
