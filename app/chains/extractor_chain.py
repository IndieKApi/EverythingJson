from langchain_core.prompts import ChatPromptTemplate

from app.models.schemas import DocumentOutput
from app.services.llm_service import get_llm

llm = get_llm()

structured_llm = llm.with_structured_output(DocumentOutput)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert document parser.

Extract structured information from the document.

Return:
- title
- summary
- keywords
- sections

If something is missing, make your best effort.
Return only structured data.
            """,
        ),
        ("human", "{document}")
    ]
)

chain = prompt | structured_llm