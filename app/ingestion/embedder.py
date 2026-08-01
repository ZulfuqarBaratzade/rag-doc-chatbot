# app/ingestion/embedder.py

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import loader

pdf_path = "/home/neptune/Desktop/projects/rag-doc-chatbot/app/ingestion/exam.pdf"

# 1. Yükləmə
docs = [
    Document(page_content=page_text, metadata={"page": i, "source": pdf_path})
    for i, page_text in enumerate(loader.loader(pdf_path))
]

# 2. Chunking
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)
print(f"Toplam chunk sayı: {len(chunks)}")

# 3. Embedding modeli
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# 4. Chroma-ya yazma
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./data/processed/chroma_db"
)
print(f"Toplam vektor sayı: {vectorstore._collection.count()}")

# 5. Test axtarışı
results = vectorstore.similarity_search("imtahanın mövzusu nədir", k=3)
for r in results:
    print(r.page_content[:200])
    print(r.metadata)
    print("---")