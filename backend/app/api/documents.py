from fastapi import APIRouter, UploadFile, File
import os
from app.services.pdf_service import extract_text
from app.services.vector_service import add_documents

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    text = extract_text(file_path)
    chunks = [text[i:i+500] for i in range(0, len(text), 500)]
    add_documents(chunks)

    return {"msg": "Document processed"}