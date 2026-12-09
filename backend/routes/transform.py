
import logging

from fastapi import APIRouter, HTTPException

from backend.schemas.request_models import TransformRequest
from backend.services.transformation_service import transform_content


logger = logging.getLogger(__name__)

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
        logger.exception("Validation error during content transformation")

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        logger.exception("Unexpected error during content transformation")

        raise HTTPException(
            status_code=500,
            detail="Content transformation failed."
        )
