# Multi-Document RAG Question Answering

A **Retrieval-Augmented Generation (RAG)** system that lets you upload documents (PDF, DOCX, PPTX, CSV, TXT) and ask natural language questions about their content. Built with FastAPI, ChromaDB, Sentence Transformers, and Mistral AI.

---

## Project Structure

```
rag_project/
├── pdf_rag_project/
│   ├── backend/
│   │   ├── main.py           # FastAPI server – upload & ask endpoints
│   │   ├── ingest.py         # Unified ingestion pipeline
│   │   ├── file_loader.py    # Text extractor for PDF/DOCX/PPTX/CSV/TXT
│   │   ├── pdf_loader.py     # Legacy PDF-only extractor
│   │   ├── chunker.py        # Text chunking with overlap
│   │   ├── embedder.py       # Sentence-transformers embeddings
│   │   ├── vectordb.py       # ChromaDB vector store (store & retrieve)
│   │   ├── llm.py            # Mistral AI LLM client
│   │   ├── test.py           # Manual CLI test script
│   │   └── uploads/          # Uploaded files (auto-created)
│   ├── frontend/
│   │   ├── index.html        # Web chat UI
│   │   ├── style.css         # Dark theme styling
│   │   ├── script.js         # Frontend logic (fetch API)
│   │   └── app.py            # Streamlit frontend (alternative)
│   ├── data/
│   │   └── chroma_db/        # Persistent ChromaDB storage
│   └── requirements.txt
├── .vscode/
│   └── settings.json
└── README.md
```

---

## Features

| Feature | Description |
|---------|-------------|
| **Multi-format support** | Upload PDF, DOCX, PPTX, CSV, and TXT files |
| **Intelligent chunking** | Overlapping text chunks (1000 chars, 200 overlap) for better retrieval |
| **Vector search** | ChromaDB + `all-MiniLM-L6-v2` embeddings for semantic similarity |
| **LLM answering** | Mistral AI (`mistral-small-latest`) generates answers strictly from retrieved context |
| **Confidence filtering** | Skips results with distance > 1.5 to avoid hallucination |
| **Multiple UIs** | Streamlit app or custom HTML/CSS/JS web interface |
| **CORS enabled** | Cross-origin requests allowed for frontend development |
| **Persistent storage** | ChromaDB data survives restarts via persistent client |

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Framework** | FastAPI (Python) |
| **Vector DB** | ChromaDB (persistent) |
| **Embeddings** | `sentence-transformers/all-MiniLM-L6-v2` |
| **LLM** | Mistral AI (`mistral-small-latest`) |
| **Text extraction** | PyPDF (`pypdf`), python-docx (`docx`), python-pptx (`pptx`), pandas (CSV) |
| **Frontend (Web)** | Vanilla HTML, CSS (Poppins font), JavaScript (Fetch API) |
| **Frontend (Streamlit)** | Streamlit + Requests |
| **Server** | Uvicorn |

---

## How It Works

```
User uploads file  →  FastAPI POST /upload
                           │
                    file_loader.extract_text()
                    (PDF / DOCX / PPTX / CSV / TXT)
                           │
                    chunker.create_chunks()
                    (1000 chars / 200 overlap)
                           │
                    vectordb.store_chunks()
                    (ChromaDB persistent collection)
                           │
User asks question  →  FastAPI GET /ask
                           │
                    vectordb.retrieve_chunks()
                    (semantic search, top-3, distance < 1.5)
                           │
                    llm.ask_llm(question, context)
                    (Mistral API with strict prompt)
                           │
                    Response returned as JSON
```

### Ingestion Pipeline (`ingest.py`)

1. **Extract** text from the uploaded file via `file_loader.py` (handles all 5 formats)
2. **Validate** that text was actually extracted
3. **Chunk** the text into overlapping segments (1000 chars each, 200 overlap)
4. **Store** chunks in ChromaDB with auto-generated UUIDs

### Query Pipeline (`main.py` / `vectordb.py` / `llm.py`)

1. User sends a question to `GET /ask?question=...`
2. ChromaDB performs semantic search over stored chunks
3. If the top result's distance exceeds **1.5**, return "not found" (hallucination guard)
4. Otherwise, feed the top-3 chunks as context to **Mistral AI** with a strict instruction prompt
5. Returns the LLM's answer as JSON

---

## Installation

```bash
# 1. Clone the repository
git clone <repo-url>
cd rag_project/pdf_rag_project

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate   # Linux/Mac
# venv\Scripts\activate    # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Setup

### Environment Variables

Create a `.env` file in `pdf_rag_project/`:

```env
API_KEY=your_mistral_api_key_here
```

Get a free API key at [console.mistral.ai](https://console.mistral.ai).

---

## Running the Project

### 1. Start the Backend (FastAPI)

```bash
cd pdf_rag_project
uvicorn backend.main:app --reload
```

API runs at `http://127.0.0.1:8000`

- `GET  /`              – Health check
- `POST /upload`        – Upload a file (multipart/form-data)
- `GET  /ask?question=` – Ask a question

### 2. Start a Frontend

**Option A – Web UI (HTML/CSS/JS):**

Open `frontend/index.html` in a browser or use VS Code Live Server.

**Option B – Streamlit UI:**

```bash
streamlit run frontend/app.py
```

---

## API Endpoints

### `POST /upload`

Upload a document for processing.

| Parameter | Type | Description |
|-----------|------|-------------|
| `file` | File | The document to upload (PDF, DOCX, PPTX, CSV, TXT) |

**Response:**
```json
{
  "message": "File uploaded and processed successfully",
  "file_type": ".pdf",
  "result": "Ingestion successful (12 chunks created)"
}
```

### `GET /ask`

Ask a question about uploaded documents.

| Parameter | Type | Description |
|-----------|------|-------------|
| `question` | string | Natural language question |

**Response:**
```json
{
  "answer": "The document explains that Python is a high-level programming language..."
}
```

### `GET /`

Health check.

```json
{
  "message": "Multi-File RAG API Running"
}
```

---

## Supported File Types

| Type | Extension | Library Used |
|------|-----------|-------------|
| PDF | `.pdf` | `pypdf` |
| Word | `.docx` | `python-docx` |
| PowerPoint | `.pptx` | `python-pptx` |
| CSV | `.csv` | `pandas` |
| Plain Text | `.txt` | Built-in |

---

## Configuration

| Parameter | Location | Default |
|-----------|----------|---------|
| Chunk size | `chunker.py:3` | 1000 characters |
| Chunk overlap | `chunker.py:4` | 200 characters |
| Number of results | `vectordb.py:17` | 3 |
| Distance threshold | `vectordb.py:26` | 1.5 |
| ChromaDB path | `vectordb.py:6` | `../data/chroma_db` |
| Upload directory | `main.py:16` | `backend/uploads/` |
| Allowed extensions | `main.py:20` | .pdf, .docx, .pptx, .csv, .txt |
| LLM model | `llm.py:43` | `mistral-small-latest` |
| API base URL | `llm.py:32` | `https://api.mistral.ai/v1/chat/completions` |

---

## Testing

```bash
# Run the manual test script (update the file path first)
cd backend
python test.py
```

---

## Future Improvements

- [ ] Ollama integration (already in requirements.txt) for local LLM inference
- [ ] Document deletion endpoint
- [ ] Listing / managing uploaded documents
- [ ] Retrieval feedback (thumbs up/down)
- [ ] Streaming responses via Server-Sent Events (SSE)
- [ ] OCR for scanned PDFs
- [ ] User authentication and multi-tenant collections
