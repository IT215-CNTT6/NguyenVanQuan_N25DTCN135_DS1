from pydantic import BaseModel
from typing import Optional,Any

class room_typeBase (BaseModel):
    name: str 

class room_typeResponse(room_typeBase):
    id: int 
    class Config:
        from_attributes = True

class RoomCreateDTO():
    room_no : str 
    price : float 
    room_type_id : int 

class RoomResponse(RoomCreateDTO):
    id: int 
    room_type : Optional[room_typeBase]
    class Config:
            from_attributes = True


class RoomSuccess(RoomCreateDTO):
    statusCode: int 
    error: Optional[Any]
    message: str 
    data: Optional[RoomResponse]
    class Config:
            from_attributes = True

def success_response(statusCode,error,message,data):
    statusCode = statusCode,
    error = error,
    message = message,
    data = data