from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

client = AsyncIOMotorClient(settings.MONGO_URL)

db = client["groovy_aahar_event"]

dbb = client["groovy"]


visitor_collection = db["visitors"]
feedback_collection = db["feedbacks"]
distributor_inquiry_collection = db["distributor_inquiries"]

employee_collection = dbb["employee_profiles"]
designation_collection = dbb["app_designations"]