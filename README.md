# ResearchPilot AI

An Agentic Research Assistant powered by Local LLMs, RAG, and Vector Search.

ResearchPilot AI enables users to upload research papers, technical documentation, manuals, reports, and PDFs, automatically build a knowledge base, generate summaries, extract key entities, and answer questions using Retrieval-Augmented Generation (RAG).

The project runs completely locally using Ollama, ensuring privacy and eliminating external API costs.

---

## Features

### Document Processing

* PDF ingestion
* Automatic text extraction
* Recursive chunking
* Vector embedding generation

### Knowledge Retrieval

* ChromaDB vector database
* Semantic similarity search
* Context-aware retrieval
* Source-grounded responses

### AI Agents

#### Summary Agent

Generates concise summaries of uploaded documents.

#### Entity Extraction Agent

Identifies:

* People
* Organizations
* Technologies
* Topics

#### RAG Agent

Answers user questions using retrieved document context.

### Local LLM Support

Runs entirely on Ollama:

* llama3.2
* nomic-embed-text

No OpenAI API key required.

---

## Architecture

```text
PDF Upload
    │
    ▼

Document Loader
    │
    ▼

Text Chunking
    │
    ▼

Embedding Generation
    │
    ▼

ChromaDB
    │
    ▼

Retriever
    │
    ▼

LLM Agent
    │
    ▼

Answer Generation
```

---

## Project Structure

```text
ResearchPilot/

├── app.py
│
├── agents/
│   ├── summary_agent.py
│   ├── entity_agent.py
│   ├── rag_agent.py
│
├── ingestion/
│   ├── loader.py
│   ├── chunker.py
│   ├── embedder.py
│
├── vectordb/
│   └── chroma_store.py
│
├── data/
│
├── reports/
│
├── requirements.txt
│
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/researchpilot-ai.git

cd researchpilot-ai
```

### Create Environment

```bash
python -m venv env-rag
```

Activate:

#### Windows

```bash
env-rag\Scripts\activate
```

#### Linux/Mac

```bash
source env-rag/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download:

https://ollama.com

### Pull Models

```bash
ollama pull llama3.2

ollama pull nomic-embed-text
```

Verify:

```bash
ollama list
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Example Workflow

1. Upload a PDF.
2. Automatic vector database creation.
3. Generate document summary.
4. Extract key entities.
5. Ask questions.
6. Receive context-grounded answers.

---

## Technologies Used

* Python
* Streamlit
* LangChain
* Ollama
* ChromaDB
* Llama 3.2
* Nomic Embed Text

---

## Future Improvements

* Hybrid Search (BM25 + Vector Search)
* Reranking
* Multi-document collections
* Citation support
* LangGraph workflows
* Evaluation using RAGAS
* Report generation
* Docker deployment

---

## Motivation

The project was built to explore modern Retrieval-Augmented Generation systems and demonstrate practical implementation of local AI assistants for research and knowledge management.

All inference runs locally using open-source models, ensuring privacy, low operational cost, and reproducibility.

## Demo

### Upload Documents

![Upload](assets/upload_page.png)

### Document Summary

![Summary](assets/summary_page.png)

### Question Answering

![QA](assets/qa_page.png)