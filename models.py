from pydantic import BaseModel
from typing import Optional

class PostEmp(BaseModel):
    id: int
    name: str
    email: str
    j_id: int

class PatchEmp(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    j_id: Optional[int] = None

class putemp(BaseModel):
    name:str
    email:str
    j_id:int

