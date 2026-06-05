from pydantic import BaseModel, EmailStr


class LeadCreate(BaseModel):

    name: str

    email: EmailStr

    phone: str