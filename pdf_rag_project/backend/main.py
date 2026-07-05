from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import uuid
import logging

from backend.vectordb import retrieve_chunks
from backend.llm import ask_llm
from backend.ingest import ingest_file   # 🔥 FIXED

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# 🔥 MULTI-FILE SUPPORT
ALLOWED_EXTENSIONS = {".pdf", ".docx", ".pptx", ".csv", ".txt"}

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# =========================
# 🏠 HOME
# =========================
@app.get("/")
def home():
    return {"message": "Multi-File RAG API Running"}


# =========================
# 📤 UPLOAD FILE (ALL TYPES)
# =========================
@app.post("/upload")
def upload_file(file: UploadFile = File(...)):

    ext = os.path.splitext(file.filename)[1].lower()

    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Only these file types are supported: {ALLOWED_EXTENSIONS}"
        )

    safe_filename = f"{uuid.uuid4()}{ext}"
    save_path = os.path.join(UPLOAD_DIR, safe_filename)

    try:
        # Save uploaded file
        with open(save_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        file.file.close()

        # 🔥 Ingest file (PDF/DOCX/PPTX/CSV/TXT)
        result = ingest_file(save_path)

        return {
            "message": "File uploaded and processed successfully",
            "file_type": ext,
            "result": result
        }

    except Exception as e:
        logger.error(f"Upload failed: {e}")

        if os.path.exists(save_path):
            os.remove(save_path)

        raise HTTPException(status_code=500, detail=str(e))


# =========================
# ❓ ASK QUESTION
# =========================
@app.get("/ask")
def ask_question(question: str):

    try:
        results = retrieve_chunks(question)

        if not results:
            return {
                "answer": "I could not find relevant information in uploaded documents."
            }

        context = "\n".join(results)
        answer = ask_llm(question, context)

        return {"answer": answer}

    except Exception as e:
        logger.error(f"Ask failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))