from sqlalchemy.orm import Session
from schema import RoomCreateDTO
from model import RoomModel
from schema import success_response
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException

def create_room(db:Session,room:RoomCreateDTO ):
    try:
        newRoom = RoomModel(
            room_no = room.room_no,
            price = room.price,
            room_type_id = room.room_type_id
        )
        db.add(newRoom)
        db.commit()
        db.refresh(newRoom)
        return success_response(201,"CREATE SUCCESS",None,newRoom)
    except SQLAlchemyError as s:
        db.rollback()
        raise HTTPException(status_code=500,detail=f"NOT DEFINE (str{s})")

def get_all(db: Session):
    data = db.query(RoomModel).all()
    return success_response(201,"CREATE SUCCESS",None,data)