from datetime import date

from pydantic import BaseModel


class FlightQuery(BaseModel):
    """用户机票搜索请求。"""

    origin: str
    destination: str
    depart_date: date
    return_date: date
    passengers: int = 1
