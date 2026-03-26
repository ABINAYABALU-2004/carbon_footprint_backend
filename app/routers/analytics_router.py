from fastapi import APIRouter
from app.database.mongodb import db

router = APIRouter(prefix="/user", tags=["User Analytics"])


@router.get("/analytics/{user_id}/{year}")
async def get_user_analytics(user_id: str, year: int):

    pipeline = [
        {
            "$match": {
                "user_id": user_id,
                "year": year
            }
        },
        {
            "$group": {
                "_id": "$month",
                "total": {"$sum": "$total_emission"}
            }
        }
    ]

    data = await db.emissions.aggregate(pipeline).to_list(length=None)

    # Month order
    month_order = [
        "january","february","march","april","may","june",
        "july","august","september","october","november","december"
    ]

    month_map = {item["_id"]: item["total"] for item in data}

    result = []

    for m in month_order:
        result.append({
            "month": m,
            "total": round(month_map.get(m, 0), 2)
        })

    return result