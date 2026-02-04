from pydantic import BaseModel, HttpUrl, EmailStr

class User(BaseModel):
    id: int
    email: EmailStr
    first_name: str
    last_name: str
    avatar: HttpUrl