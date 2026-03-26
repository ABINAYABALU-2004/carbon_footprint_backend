from app.database.mongodb import user_collection
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


# REGISTER USER
async def register_user(user_data):

    existing_user = await user_collection.find_one({
        "email": user_data.email
    })

    if existing_user:
        return None

    new_user = {
        "name": user_data.name,
        "email": user_data.email,
        "password": hash_password(user_data.password),
        "role": user_data.role,
        "housetype": user_data.housetype,
        "members": int(user_data.members),
        "address": user_data.address
    }

    result = await user_collection.insert_one(new_user)

    print("Inserted User ID:", result.inserted_id)

    new_user["_id"] = str(result.inserted_id)

    return new_user


# LOGIN USER
async def login_user(email: str, password: str):

    user = await user_collection.find_one({
        "email": email
    })

    if not user:
        return None

    if not verify_password(password, user["password"]):
        return None

    token = create_access_token({
        "sub": user["email"],
        "role": user["role"]
    })

    # ⭐ IMPORTANT: return user id
    return {
        "_id": str(user["_id"]),
        "email": user["email"],
        "role": user["role"],
        "token": token
    }