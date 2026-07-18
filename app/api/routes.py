from fastapi import APIRouter, Body, UploadFile, File
from pathlib import Path
import shutil

from app.services.parser_service import parse_document
from app.models.schemas import DocumentOutput
from app.loaders.document_loader import load_document
from app.loaders.url_loader import load_url
from app.models.schemas import URLRequest

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

router = APIRouter()

@router.post("/extract/text")
def extract_text(text: str = Body(..., media_type="text/plain")):
    print(text)
    return parse_document(text, DocumentOutput)



@router.post("/extract/file")
async def extract_file(file: UploadFile = File(...)):

    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = load_document(str(file_path))

    return parse_document(text, DocumentOutput)

@router.post(
    "/extract/url",
    response_model=DocumentOutput
)
def extract_url(request: URLRequest):

    text = load_url(str(request.url))

    return parse_document(text, DocumentOutput)
