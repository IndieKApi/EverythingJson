from app.services.parser_service import parse_document

text = """
LangChain is an open-source framework.

It helps developers build LLM applications.

It supports RAG, Agents, Tools and Memory.
"""

result = parse_document(text)

print(result)