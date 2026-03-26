from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.database.mongodb import db

router = APIRouter(prefix="/emissions", tags=["Emissions"])


# ==============================
# MODEL
# ==============================

class EmissionData(BaseModel):
    user_id: str
    electricity: float
    petrol: float
    water: float
    month: str
    year: int
    family_members: int


# ==============================
# ADD EMISSION DATA
# ==============================

@router.post("/add")
async def add_emission(data: EmissionData):

    electricity_factor = 0.82
    petrol_factor = 2.31
    water_factor = 0.0003

    total = (
        data.electricity * electricity_factor +
        data.petrol * petrol_factor +
        data.water * water_factor
    )

    emission_data = {
        "user_id": data.user_id,
        "electricity": data.electricity,
        "petrol": data.petrol,
        "water": data.water,
        "month": data.month.lower(),
        "year": data.year,
        "family_members": data.family_members,
        "total_emission": round(total, 2)
    }

    result = await db.emissions.insert_one(emission_data)

    return {
        "message": "Emission saved successfully",
        "id": str(result.inserted_id),
        "total_emission": round(total, 2)
    }


# ==============================
# USER MONTHLY REPORT
# ==============================

@router.get("/report/monthly/{user_id}/{year}")
async def monthly_report(user_id: str, year: int):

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


# ==============================
# SINGLE MONTH REPORT
# ==============================

@router.get("/report/{user_id}/{month}/{year}")
async def single_month_report(user_id: str, month: str, year: int):

    data = await db.emissions.find_one(
        {
            "user_id": user_id,
            "month": month.lower(),
            "year": year
        },
        {"_id": 0}
    )

    if not data:
        raise HTTPException(status_code=404, detail="No data found")

    return data


# ==============================
# USER YEARLY REPORT
# ==============================

@router.get("/report/annual/{user_id}")
async def annual_report(user_id: str):

    pipeline = [
        {"$match": {"user_id": user_id}},
        {
            "$group": {
                "_id": "$year",
                "total": {"$sum": "$total_emission"}
            }
        },
        {"$sort": {"_id": 1}}
    ]

    data = await db.emissions.aggregate(pipeline).to_list(length=None)

    result = []

    for item in data:
        result.append({
            "year": item["_id"],
            "total": round(item["total"], 2)
        })

    return result


# ==============================
# ADMIN MONTHLY REPORT (ALL USERS)
# ==============================

@router.get("/admin/monthly/{year}")
async def admin_monthly_report(year: int):

    pipeline = [
        {"$match": {"year": year}},
        {
            "$group": {
                "_id": "$month",
                "total": {"$sum": "$total_emission"}
            }
        }
    ]

    data = await db.emissions.aggregate(pipeline).to_list(length=None)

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


# ==============================
# ADMIN YEARLY REPORT (ALL USERS)
# ==============================

@router.get("/admin/yearly")
async def admin_yearly_report():

    pipeline = [
        {
            "$group": {
                "_id": "$year",
                "total": {"$sum": "$total_emission"}
            }
        },
        {"$sort": {"_id": 1}}
    ]

    data = await db.emissions.aggregate(pipeline).to_list(length=None)

    result = []

    for item in data:
        result.append({
            "year": item["_id"],
            "total": round(item["total"], 2)
        })

    return result


# ==============================
# TOTAL COMMUNITY EMISSION
# ==============================

@router.get("/total")
async def get_total_emission():

    pipeline = [
        {
            "$group": {
                "_id": None,
                "total": {"$sum": "$total_emission"}
            }
        }
    ]

    result = await db.emissions.aggregate(pipeline).to_list(length=1)

    if not result:
        return {"total_emission": 0}

    return {"total_emission": round(result[0]["total"], 2)}


# ==============================
# VIEW ALL DATA
# ==============================

@router.get("/all")
async def get_all_emissions():

    emissions = await db.emissions.find().to_list(length=None)

    for item in emissions:
        item["_id"] = str(item["_id"])

    return emissions