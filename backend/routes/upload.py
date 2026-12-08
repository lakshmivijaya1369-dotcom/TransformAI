
from fastapi import APIRouter, UploadFile, File

from backend.services.file_service import extract_text


router = APIRouter(
    prefix="/api",
    tags=["Document Upload"]
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...)
):

    extracted_text = await extract_text(file)

    return {
        "status": "success",
        "filename": file.filename,
        "message": "Document uploaded and text extracted successfully.",
        "character_count": len(extracted_text),
        "extracted_text": extracted_text
    }
