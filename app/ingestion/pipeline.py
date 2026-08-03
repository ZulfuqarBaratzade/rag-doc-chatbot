from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from app.ingestion.loader import loader

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHROMA_DIR = "./data/processed/chroma_db"


def ingest_pdf(pdf_path: str) -> int:
    """PDF-i yükləyir, chunk-layır, embedding edir və Chroma-ya yazır.
    Chunk sayını qaytarır."""

    docs = [
        Document(page_content=page_text, metadata={"page": i, "source": pdf_path})
        for i, page_text in enumerate(loader(pdf_path))
    ]

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DIR
    )

    return len(chunks)