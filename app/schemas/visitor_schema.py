from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class VisitorSchema(BaseModel):
    id: str
    name: str
    phone: str
    email: str
    gst: Optional[str] = None
    state: Optional[str] = None
    city: Optional[str] = None
    pincode: Optional[str] = None
    industryType: Optional[str] = None
    channelType: Optional[str] = None
    createdAt: str
    remarks: Optional[str] = None

class VisitorResponseSchema(BaseModel):
    _id: str
    id: str
    name: str
    phone: str
    email: str
    gst: Optional[str] = None
    state: Optional[str] = None
    city: Optional[str] = None
    pincode: Optional[str] = None
    industryType: Optional[str] = None
    channelType: Optional[str] = None
    createdAt: str
    remarks: Optional[str] = None
    image_url: str
    audio_url: str
    uploadedAt: datetime