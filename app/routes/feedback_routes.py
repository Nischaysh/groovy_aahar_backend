from fastapi import APIRouter
from app.schemas.feedback_schema import FeedbackSchema
from app.database.mongodb import feedback_collection

router = APIRouter(prefix="/feedback", tags=["Feedback"])


@router.post("/submit")
async def submit_feedback(data: FeedbackSchema):

    feedback_doc = data.dict()

    result = await feedback_collection.insert_one(feedback_doc)

    return {
        "success": True,
        "message": "Feedback submitted successfully",
        "id": str(result.inserted_id)
    }