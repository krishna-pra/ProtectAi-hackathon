from pydantic import BaseModel
from typing import Any

class DetectionResponse(BaseModel):
    image_name: str
    fingerprint: str
    serp_results: Any
    misuse_score: float
    summary: str
