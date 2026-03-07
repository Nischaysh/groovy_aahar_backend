from typing import Optional

from fastapi import APIRouter, File, Form, UploadFile

from app.database.mongodb import visitor_collection

router = APIRouter()

@router.post("/upload-visitor")
async def upload_visitor(
    id: str = Form(...),
    name: str = Form(...),
    phone: str = Form(...),
    email: str = Form(...),
    gst: str = Form(None),
    state: str = Form(None),
    city: str = Form(None),
    pincode: str = Form(None),
    industryType: str = Form(None),
    channelType: str = Form(None),
    createdAt: str = Form(...),
    remarks: str = Form(None),
    image: Optional[UploadFile] = File(None),
    audio: Optional[UploadFile] = File(None)
):

    # 🔴 DUPLICATE CHECK
    existing = await visitor_collection.find_one({"id": id})
    if existing:
        return {"success": False, "message": "Already uploaded"}

    from app.schemas.visitor_schema import VisitorSchema
    from app.services.upload_service import process_visitor_upload

    data = VisitorSchema(
        id=id,
        name=name,
        phone=phone,
        email=email,
        gst=gst,
        state=state,
        city=city,
        pincode=pincode,
        industryType=industryType,
        channelType=channelType,
        createdAt=createdAt,
        remarks=remarks
    )

    await process_visitor_upload(data, image, audio)

    return {
        "success": True,
        "message": "Visitor uploaded successfully"
    }