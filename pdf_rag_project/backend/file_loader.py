import os
import pandas as pd
from pypdf import PdfReader
from docx import Document
from pptx import Presentation

def extract_text(file_path: str):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return load_pdf(file_path)

    elif ext == ".docx":
        return load_docx(file_path)

    elif ext == ".pptx":
        return load_pptx(file_path)

    elif ext == ".csv":
        return load_csv(file_path)

    elif ext == ".txt":
        return load_txt(file_path)

    else:
        raise ValueError(f"Unsupported file type: {ext}")
    
def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text
    
def load_docx(path):
    doc = Document(path)
    return "\n".join([para.text for para in doc.paragraphs])

def load_pptx(path):
    ppt = Presentation(path)
    text = ""

    for slide in ppt.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"

    return text

def load_csv(path):
    df = pd.read_csv(path)
    return df.to_string(index=False)

def load_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()