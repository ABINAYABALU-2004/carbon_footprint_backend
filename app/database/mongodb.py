from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

client = AsyncIOMotorClient("mongodb+srv://abibalu365_db_user:bUlCWWOpEj2tjSCv@cluster0.rkrsluy.mongodb.net/?appName=Cluster0")

db = client["abibalu365_db_user"]

user_collection = db["users"]
