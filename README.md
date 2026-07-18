EverythingJSON is an AI-powered document extraction and structured parsing API built with FastAPI, LangChain, and Google Gemini. It transforms unstructured content from text, documents, or web pages into clean, structured JSON, making it easy to integrate with AI applications, RAG pipelines, automation workflows, and data processing systems.

The API accepts raw text, uploaded documents, or URLs, extracts the content, and uses an LLM to generate structured output containing:

📄 Document Title
📝 AI-generated Summary
🏷️ Keywords
📚 Structured Sections
Features
Extract structured information from plain text
Upload and parse PDF, DOCX, TXT, and Markdown files
Extract and process content directly from websites
AI-powered structured information extraction
Schema-based JSON responses using Pydantic
FastAPI REST API
Easy integration with RAG and AI applications
Supported Input Sources
Plain Text
PDF Documents
Microsoft Word (.docx)
Text Files (.txt)
Markdown Files (.md)
Web URLs
API Endpoints
Method	Endpoint	Description
POST	/extract/text	Parse raw text
POST	/extract/file	Upload and parse documents
POST	/extract/url	Extract and parse webpage content
Example Output
{
  "title": "Introduction to Artificial Intelligence",
  "summary": "A brief overview of Artificial Intelligence and its applications.",
  "keywords": [
    "AI",
    "Machine Learning",
    "Automation"
  ],
  "sections": [
    {
      "heading": "Introduction",
      "content": "Artificial Intelligence is..."
    }
  ]
}
Tech Stack
FastAPI
LangChain
Google Gemini
Pydantic
Python
LangChain Document Loaders
Use Cases
RAG Pipelines
Knowledge Base Creation
AI Document Processing
Resume Parsing
Research Paper Analysis
Website Content Extraction
Document Intelligence APIs
Enterprise Data Extraction
