from fastapi import APIRouter, UploadFile, File
from app.utils.text_splitter import split_text
from app.services.embedding import get_embeddings
from app.services.vectorstore import create_index

import io

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()

    # ✅ Handle different file types
    if file.filename.endswith(".txt"):
        text = content.decode("utf-8", errors="ignore")

    elif file.filename.endswith(".pdf"):
        from PyPDF2 import PdfReader
        pdf = PdfReader(io.BytesIO(content))
        text = ""
        for page in pdf.pages:
            text += page.extract_text() or ""

    elif file.filename.endswith(".docx"):
        from docx import Document
        doc = Document(io.BytesIO(content))
        text = "\n".join([para.text for para in doc.paragraphs])

    else:
        return {"error": "Unsupported file type"}

    # Split → Embed → Store
    chunks = split_text(text)
    embeddings = get_embeddings(chunks)
    create_index(chunks, embeddings)

    return {"message": "File uploaded and processed successfully"}