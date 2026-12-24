# FinQuery — Multilingual Financial RAG Assistant

**An AI-powered financial question-answering system built with Retrieval-Augmented Generation (RAG).**

FinQuery is a multilingual financial assistant designed to retrieve and analyze information from banking reports and financial statements. It combines semantic search, cross-encoder reranking, and Large Language Models (LLMs) to provide context-grounded answers with source references.

The system is built around a French financial document corpus and supports questions in French, English, and Arabic.

---

## Overview

Financial reports contain large volumes of structured and unstructured information. Finding accurate answers manually can be time-consuming, especially when dealing with lengthy annual reports and financial statements.

FinQuery addresses this challenge through a Retrieval-Augmented Generation pipeline that retrieves relevant passages from financial documents and uses an LLM to generate answers grounded in the retrieved context.

### Key Features

- **Multilingual Question Answering:** Ask financial questions in French, English, or Arabic.
- **PDF Document Processing:** Extract text from financial reports and financial statements.
- **OCR Integration:** Recover text from scanned or image-based PDF pages using Tesseract OCR.
- **Semantic Retrieval:** Retrieve relevant document passages using multilingual embeddings.
- **Cross-Encoder Reranking:** Improve retrieval relevance by reordering candidate passages.
- **Grounded Answer Generation:** Generate answers using Gemma 3 through Ollama.
- **Source Attribution:** Display document references and page information to support generated answers.

---

## Architecture

FinQuery follows a modular Retrieval-Augmented Generation
architecture composed of four main stages:

1. Document ingestion and indexing
2. Semantic retrieval and reranking
3. Context-grounded answer generation
4. User interaction through Streamlit

```mermaid

flowchart TB

    subgraph ING["01 — DOCUMENT INGESTION & INDEXING"]
        A["Financial PDF Documents"] --> B["PyMuPDF<br/>Text Extraction"]
        B --> C{"Text available?"}
        C -->|Yes| E["Extracted Text"]
        C -->|No| D["Tesseract OCR<br/>French"]
        D --> E
        E --> F["Text Cleaning"]
        F --> G["Document Chunking<br/>1000 chars / 150 overlap"]
        G --> H["Multilingual Embeddings<br/>multilingual-e5-base"]
        H --> I[("ChromaDB<br/>Vector Store")]
    end

    subgraph RET["02 — RETRIEVAL & RERANKING"]
        J["User Question<br/>FR / EN / AR"] --> K["Query Embedding<br/>multilingual-e5-base"]
        K --> L["Semantic Search<br/>Top 30 Candidates"]
        I --> L
        L --> M["Cross-Encoder Reranker<br/>bge-reranker-v2-m3"]
        M --> N["Top 5 Relevant Chunks"]
    end

    subgraph GEN["03 — ANSWER GENERATION"]
        N --> O["Context Construction<br/>Documents + Metadata"]
        O --> P["Gemma 3 4B<br/>via Ollama"]
        P --> Q["Grounded Answer"]
        Q --> R["Source Attribution<br/>Document + Page"]
    end

    subgraph UI["04 — USER INTERFACE"]
        S["Streamlit Application"]
        R --> S
        S --> J
    end

    classDef input fill:#172554,stroke:#3B82F6,color:#FFFFFF
    classDef process fill:#123047,stroke:#0EA5E9,color:#FFFFFF
    classDef storage fill:#164E63,stroke:#22D3EE,color:#FFFFFF
    classDef output fill:#14532D,stroke:#22C55E,color:#FFFFFF

    class A,J input
    class B,D,F,G,H,K,L,M,N,O,P process
    class I storage
    class Q,R,S output



### RAG Pipeline

| Stage | Description |
|---|---|
| Document Loading | Loads financial PDF documents. |
| Text Extraction | Extracts PDF text and applies OCR when necessary. |
| Text Cleaning | Normalizes extracted content and removes unwanted characters. |
| Chunking | Splits documents into overlapping text segments. |
| Embedding | Generates multilingual vector representations. |
| Vector Storage | Stores embeddings and metadata in ChromaDB. |
| Retrieval | Retrieves candidate passages using semantic similarity. |
| Reranking | Reorders candidates using a cross-encoder model. |
| Generation | Uses Gemma 3 to generate context-grounded answers. |

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM | Gemma 3 4B |
| LLM Runtime | Ollama |
| Embedding Model | `intfloat/multilingual-e5-base` |
| Reranker | `BAAI/bge-reranker-v2-m3` |
| Vector Database | ChromaDB |
| PDF Processing | PyMuPDF |
| OCR | Tesseract OCR |
| RAG Framework | LangChain |
| Interface | Streamlit |

---

## Project Structure

```text
FinQuery/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── raw/
│   │   ├── public/
│   │   └── synthetic/
│   │
│   └── processed/
│
├── src/
│   ├── document_loader.py
│   ├── text_cleaner.py
│   ├── chunker.py
│   ├── storage.py
│   ├── embedding.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── reranker.py
│   └── generator.py
│
└── evaluation/
    ├── check_pages.py
    └── test_retriever.py
```

---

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

### 4. Install and configure Ollama

Install Ollama from:

https://ollama.com/

Download the model:

```bash
ollama pull gemma3:4b
```

Make sure the Ollama service is running before launching the application.

### 5. Install Tesseract OCR

Install Tesseract OCR and the French language data.

The OCR executable path may need to be configured in `src/document_loader.py`, depending on your operating system.

---

## Running FinQuery

### 1. Prepare the financial documents

Place your authorized PDF documents inside:

```text
data/raw/public/
```

### 2. Build the document index

Run:

```bash
python -m src.document_loader
```

This process extracts text, applies OCR when necessary, cleans the content, generates chunks, and saves the processed documents.

### 3. Launch the application

```bash
streamlit run app.py
```

---

## Evaluation

FinQuery includes evaluation scripts to inspect document extraction and test retrieval behavior.

```bash
python -m evaluation.check_pages
```

```bash
python -m evaluation.test_retriever
```

The evaluation process focuses on:

- Document extraction quality.
- Retrieval relevance.
- Reranking effectiveness.
- Accuracy of generated answers.
- Source attribution and traceability.
- Multilingual query handling.

Quantitative evaluation metrics and benchmark results will be added after systematic testing.

---

## Future Improvements

- Hybrid retrieval combining dense and keyword-based search.
- Query translation and multilingual retrieval optimization.
- Advanced retrieval evaluation using Recall@K, MRR, and nDCG.
- Improved answer evaluation and hallucination detection.
- Enhanced document and source visualization.
- Support for additional financial document formats.

---

## Author

**Hadil Bousnina**

AI Engineering Student | ENSI

[GitHub](https://github.com/HadilBousnina)

---

*FinQuery — Making financial information easier to retrieve, understand, and explore.*