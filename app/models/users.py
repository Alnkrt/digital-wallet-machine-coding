from pydantic import BaseModel


class User(BaseModel):
    id : int
    name: str
    pan_number: str
    address: str
    email: str