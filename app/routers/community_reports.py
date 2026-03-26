from fastapi import APIRouter
from app.database.mongodb import db

router = APIRouter(prefix="/community", tags=["Community Reports"])

@router.get("/reports")
async def get_community_reports():
    """
    Fetch all community emissions records from MongoDB
    """
    # Async cursor -> convert to list
    emissions = await db.emissions.find({}, {"_id": 0}).to_list(length=None)
    return emissions