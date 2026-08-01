from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import loader

pdf_path = "/home/neptune/Desktop/projects/rag-doc-chatbot/app/ingestion/exam.pdf"

# hər səhifəni ayrı Document kimi saxla, page metadata ilə
docs = [
    Document(page_content=page_text, metadata={"page": i, "source": pdf_path})
    for i, page_text in enumerate(loader.loader(pdf_path))
]

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(docs)  # split_text yox, split_documents

print(f"Toplam chunk sayı: {len(chunks)}")
print(chunks[0].page_content)
print(chunks[0].metadata)  # {'page': 0, 'source': '...'}