from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredWordDocumentLoader,
)

def load_document(file_path: str) -> str:
    ext = Path(file_path).suffix.lower()

    if ext == ".pdf":
        loader = PyPDFLoader(file_path)

    elif ext == ".docx":
        loader = UnstructuredWordDocumentLoader(file_path)

    elif ext in [".txt", ".md"]:
        loader = TextLoader(file_path, encoding="utf-8")

    else:
        raise ValueError("Unsupported file type")

    docs = loader.load()

    return "\n\n".join(doc.page_content for doc in docs)