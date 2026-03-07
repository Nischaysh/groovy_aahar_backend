from pydantic import BaseModel
from typing import Dict


class FeedbackSchema(BaseModel):
    name: str
    remarks: str | None = None
    ratings: Dict[str, int]
    timestamp: str
    totalRated: int
    averageRating: float