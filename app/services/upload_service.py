from datetime import datetime
from app.database.mongodb import visitor_collection
from app.services.email_service import send_visitor_email
from app.services.s3_service import upload_file


async def process_visitor_upload(data, image, audio):

    image_url = ""
    audio_url = ""
    # ✅ Upload image only if exists
    if image is not None:
        image_path = f"images/{data.id}_{data.name}.jpg"
        image_url = await upload_file(image.file, image_path)

    # ✅ Upload audio (optional)
    audio_url = ""
    if audio is not None:
        audio_path = f"audio/{data.id}_{data.name}.m4a"
        audio_url = await upload_file(audio.file, audio_path)

    visitor_data = {
        "id": data.id,
        "name": data.name,
        "phone": data.phone,
        "email": data.email,
        "gst": data.gst,
        "state": data.state,
        "city": data.city,
        "pincode": data.pincode,
        "industryType": data.industryType,
        "channelType": data.channelType,
        "createdAt": data.createdAt,
        "remarks": data.remarks,
        "image_url": image_url,
        "audio_url": audio_url,
        "uploadedAt": datetime.utcnow()
    }

    result = await visitor_collection.insert_one(visitor_data)

    visitor_data["_id"] = str(result.inserted_id)

    await send_visitor_email(data)

    return visitor_data