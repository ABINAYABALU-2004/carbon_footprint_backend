from pydantic import BaseModel, EmailStr

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str
    address: str
    members: int
    housetype: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str

