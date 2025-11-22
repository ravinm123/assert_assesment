from pydantic import BaseModel
from datetime import date

class AssertModel(BaseModel):
    name:str
    category:str
    purchase_date:date
    serial_number:str

class AssertUpdateModel(BaseModel):
    name:str |None=None
    category:str|None=None
    purchase_date:date=None
    serial_number:str|None=None