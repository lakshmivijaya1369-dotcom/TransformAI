
from pydantic import BaseModel, Field


class TransformRequest(BaseModel):

    text: str = Field(
        min_length=1,
        description="Source document text"
    )

    output_type: str = Field(
        description="Requested transformation"
    )
