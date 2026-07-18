from typing import Type
from pydantic import BaseModel

from app.services.llm_service import get_llm
from langchain_core.prompts import ChatPromptTemplate


SYSTEM_PROMPT = """
You are an expert information extraction engine.

Extract structured information from the document.

Return only valid structured output.
"""


def parse_document(text: str, schema: Type[BaseModel]):
    llm = get_llm().with_structured_output(schema)

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            ("human", "{document}")
        ]
    )

    chain = prompt | llm

    return chain.invoke({"document": text})