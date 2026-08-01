from pypdf import PdfReader

def loader(document_path):
    reader = PdfReader(document_path)
    for page in reader.pages:
        text = page.extract_text()
        if text:  # boş səhifələri (məs. şəkil-only) atla
            yield text


if __name__ == "__main__":
    path = "/home/neptune/Desktop/projects/rag-doc-chatbot/app/ingestion/exam.pdf"
    for i, page_text in enumerate(loader(path)):
        print(f"--- Page {i+1} ---")
        print(page_text[:200])  # ilk 200 simvolu göstər, test üçün

