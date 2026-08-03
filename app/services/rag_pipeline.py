from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from app.generation.llm_client import get_llm
from app.generation.prompt_templates import build_rag_prompt

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHROMA_DIR = "./data/processed/chroma_db"


def get_vectorstore():
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    return Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)


def answer_question(question: str, k: int = 3) -> dict:
    vectorstore = get_vectorstore()
    llm = get_llm()

    results = vectorstore.similarity_search(question, k=k)
    context = "\n\n".join([r.page_content for r in results])

    prompt = build_rag_prompt(context=context, question=question)
    response = llm.invoke(prompt)

    sources = [
        {"page": r.metadata.get("page"), "source": r.metadata.get("source")}
        for r in results
    ]

    return {
        "answer": response.content,
        "sources": sources
    }