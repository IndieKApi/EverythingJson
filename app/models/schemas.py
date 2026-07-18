from pydantic import BaseModel
from typing import List
from pydantic import BaseModel, HttpUrl


class URLRequest(BaseModel):
    url: HttpUrl


class TextRequest(BaseModel):
    text: str


class Section(BaseModel):
    heading: str
    content: str


class DocumentOutput(BaseModel):
    title: str
    summary: str
    keywords: List[str]
    sections: List[Section]