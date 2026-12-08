
from io import BytesIO
from pathlib import Path

from fastapi import UploadFile, HTTPException
from pypdf import PdfReader


MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


async def extract_text(uploaded_file: UploadFile):

    filename = uploaded_file.filename or ""
    extension = Path(filename).suffix.lower()

    if extension not in [".pdf", ".txt"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported."
        )

    content = await uploaded_file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 10 MB."
        )

    try:

        if extension == ".txt":

            text = content.decode("utf-8-sig")

        else:

            reader = PdfReader(BytesIO(content))

            if reader.is_encrypted:
                raise HTTPException(
                    status_code=400,
                    detail="Password-protected PDFs are not supported."
                )

            text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in this document."
            )

        return text

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=400,
            detail=f"Could not process document: {str(error)}"
        )
