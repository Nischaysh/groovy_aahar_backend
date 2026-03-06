from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

client = AsyncIOMotorClient(settings.MONGO_URL)

db = client["groovy_aahar_event"]

visitor_collection = db["visitors"]