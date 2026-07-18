from langchain_community.document_loaders import WebBaseLoader


def load_url(url: str) -> str:
    loader = WebBaseLoader(url)

    docs = loader.load()

    return "\n\n".join(doc.page_content for doc in docs)