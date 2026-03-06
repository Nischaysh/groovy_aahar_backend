from fastapi import APIRouter
from app.database.mongodb import visitor_collection
from app.services.s3_service import generate_presigned_url
from app.schemas.visitor_schema import VisitorResponseSchema
from bson import ObjectId
from typing import List

router = APIRouter(prefix="/admin", tags=["Admin"])


# ✅ GET ALL VISITORS


@router.get("/visitors", response_model=List[VisitorResponseSchema])
async def get_all_visitors() -> List[VisitorResponseSchema]:

    visitors = []

    async for visitor in visitor_collection.find().sort("uploadedAt", -1):

        visitor["_id"] = str(visitor["_id"])

        # 🔹 Handle image safely
        image_url = visitor.get("image_url", "")
        if image_url:
            # Extract file path from S3 URL: https://bucket.s3.region.amazonaws.com/path/to/file
            file_path = "/".join(image_url.split("/")[-2:])  # Gets "images/filename.jpg" or "audio/filename.m4a"
            visitor["image_url"] = generate_presigned_url(file_path)
        else:
            visitor["image_url"] = ""

        # 🔹 Handle audio safely
        audio_url = visitor.get("audio_url", "")
        if audio_url:
            # Extract file path from S3 URL: https://bucket.s3.region.amazonaws.com/path/to/file
            file_path = "/".join(audio_url.split("/")[-2:])  # Gets "images/filename.jpg" or "audio/filename.m4a"
            visitor["audio_url"] = generate_presigned_url(file_path)
        else:
            visitor["audio_url"] = ""

        visitors.append(visitor)

    return visitors


@router.get("/visitor/{visitor_id}")
async def get_single_visitor(visitor_id: str):
    visitor = await visitor_collection.find_one({"id": visitor_id})

    if not visitor:
        return {"success": False, "message": "Not found"}

    visitor["_id"] = str(visitor["_id"])

    # 🔹 Handle image safely
    image_url = visitor.get("image_url", "")
    if image_url:
        # Extract file path from S3 URL: https://bucket.s3.region.amazonaws.com/path/to/file
        file_path = "/".join(image_url.split("/")[-2:])  # Gets "images/filename.jpg" or "audio/filename.m4a"
        visitor["image_url"] = generate_presigned_url(file_path)
    else:
        visitor["image_url"] = ""

    # 🔹 Handle audio safely
    audio_url = visitor.get("audio_url", "")
    if audio_url:
        # Extract file path from S3 URL: https://bucket.s3.region.amazonaws.com/path/to/file
        file_path = "/".join(audio_url.split("/")[-2:])  # Gets "images/filename.jpg" or "audio/filename.m4a"
        visitor["audio_url"] = generate_presigned_url(file_path)
    else:
        visitor["audio_url"] = ""

    return {
        "success": True,
        "data": visitor
    }


# ✅ DELETE VISITOR
@router.delete("/visitor/{visitor_id}")
async def delete_visitor(visitor_id: str):
    result = await visitor_collection.delete_one({"id": visitor_id})

    if result.deleted_count == 0:
        return {"success": False, "message": "Not found"}

    return {"success": True, "message": "Deleted successfully"}


# ✅ SEARCH VISITORS
@router.get("/search")
async def search_visitors(q: str = ""):
    """
    Search visitors by name, phone, or email
    """
    if not q:
        return []
    
    visitors = []
    
    # Case-insensitive search across multiple fields
    search_query = {
        "$or": [
            {"name": {"$regex": q, "$options": "i"}},
            {"phone": {"$regex": q, "$options": "i"}},
            {"email": {"$regex": q, "$options": "i"}},
            {"city": {"$regex": q, "$options": "i"}},
            {"state": {"$regex": q, "$options": "i"}},
            {"industryType": {"$regex": q, "$options": "i"}}
        ]
    }
    
    async for visitor in visitor_collection.find(search_query).sort("uploadedAt", -1):
        visitor["_id"] = str(visitor["_id"])
        
        # 🔹 Handle image safely
        image_url = visitor.get("image_url", "")
        if image_url:
            file_path = "/".join(image_url.split("/")[-2:])
            visitor["image_url"] = generate_presigned_url(file_path)
        else:
            visitor["image_url"] = ""

        # 🔹 Handle audio safely
        audio_url = visitor.get("audio_url", "")
        if audio_url:
            file_path = "/".join(audio_url.split("/")[-2:])
            visitor["audio_url"] = generate_presigned_url(file_path)
        else:
            visitor["audio_url"] = ""

        visitors.append(visitor)
    
    return visitors