from fastapi import FastAPI

from app.api import chat

app = FastAPI(
    title="RAG Document Chatbot",
    description="Local, free RAG pipeline over PDF documents",
    version="0.1.0"
)

app.include_router(chat.router)


@app.get("/health")
def health():
    return {"status": "ok"}