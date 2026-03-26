from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.database.mongodb import db
from bson import ObjectId

router = APIRouter(prefix="/users", tags=["Users"])


# ==============================
# PROFILE MODEL
# ==============================

class Profile(BaseModel):
    name: str
    email: str
    password: str
    phone: str
    family_members: int
    house_type: str
    location: str


# ==============================
# UPDATE PROFILE (FOR FORM)
# ==============================

@router.post("/update-profile")
async def update_profile(data: Profile):

    await db.users.update_one(
        {"email": data.email},
        {"$set": data.dict()},
        upsert=True   # user illa na create aagum
    )

    return {"message": "Profile updated successfully"}


# ==============================
# GET ALL USERS
# ==============================

@router.get("/")
async def get_users():

    users = []

    async for user in db.users.find():

        users.append({
            "_id": str(user["_id"]),
            "name": user.get("name"),
            "email": user.get("email"),
            "role": user.get("role", "User"),
            "status": user.get("status", "Active")
        })

    return users


# ==============================
# DELETE USER
# ==============================

@router.delete("/{user_id}")
async def delete_user(user_id: str):

    try:

        result = await db.users.delete_one({"_id": ObjectId(user_id)})

        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="User not found")

        return {"message": "User deleted successfully"}

    except:
        raise HTTPException(status_code=400, detail="Invalid user id")


# ==============================
# UPDATE USER (ADMIN)
# ==============================

@router.put("/{user_id}")
async def update_user(user_id: str, data: dict):

    data.pop("_id", None)

    try:

        result = await db.users.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": data}
        )

        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="User not found")

        return {"message": "User updated successfully"}

    except:
        raise HTTPException(status_code=400, detail="Invalid user id")