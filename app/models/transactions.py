from typing import Union

from pydantic import BaseModel
from datetime import  datetime

class Transactions(BaseModel):
    id: int
    src: Union[int, None]
    dest: Union[int, None]
    amount: float
    transaction_time : datetime
    remarks: str