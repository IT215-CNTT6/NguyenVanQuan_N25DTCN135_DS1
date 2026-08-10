from database import Base 
from sqlalchemy import Column,Integer,String,Float,ForeignKey
from sqlalchemy.orm import relationship

class RoomTypeModel(Base):
    __tablename__ = "room_types"

    id = Column(Integer,primary_key=True,autoincrement=True,index=True)
    name = Column(String(50),unique=True,nullable=False)

    rooms = relationship("RoomModel",back_populates="room_type")

class RoomModel(Base):
     __tablename__ = "rooms"

     id = Column(Integer,primary_key=True,autoincrement=True)
     room_no = Column(String(50),nullable=False,unique=True)
     price = Column(Float,nullable=False)
     room_type_id = Column(Integer,ForeignKey("room_types.id"))

     room_type = relationship("RoomTypeModel",back_populates="rooms")
