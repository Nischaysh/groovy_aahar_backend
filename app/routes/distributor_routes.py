from fastapi import APIRouter
from app.schemas.distributor_schema import DistributorInquirySchema
from app.database.mongodb import distributor_inquiry_collection
from app.services.email_service import (
    send_distributor_user_email,
    send_distributor_statehead_email
)

router = APIRouter(prefix="/distributor", tags=["Distributor Inquiry"])


@router.post("/inquiry")
async def create_distributor_inquiry(data: DistributorInquirySchema):

    doc = data.dict()

    result = await distributor_inquiry_collection.insert_one(doc)

    # Send Emails
    await send_distributor_user_email(data)
    await send_distributor_statehead_email(data)

    return {
        "success": True,
        "message": "Inquiry submitted successfully",
        "id": str(result.inserted_id)
    }