import os
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.schemas.document import UploadResponse
from app.ingestion.pipeline import ingest_pdf

router = APIRouter(prefix="/documents", tags=["documents"])

UPLOAD_DIR = "./data/raw"


@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Yalnız PDF fayllarına icazə verilir")

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        chunk_count = ingest_pdf(file_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Sənəd emalı zamanı xəta: {str(e)}")

    return UploadResponse(
        filename=file.filename,
        chunks_created=chunk_count,
        status="success"
    )