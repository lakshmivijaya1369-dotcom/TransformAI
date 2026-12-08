
from fastapi import APIRouter, HTTPException

from backend.schemas.request_models import TransformRequest
from backend.services.transformation_service import transform_content


router = APIRouter(
    prefix="/api",
    tags=["Content Transformation"]
)


@router.post("/transform")
async def transform_document(request: TransformRequest):

    try:

        result = await transform_content(
            request.text,
            request.output_type
        )

        return result

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Content transformation failed."
        )
