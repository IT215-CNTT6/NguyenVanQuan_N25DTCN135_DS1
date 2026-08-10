from fastapi import FastAPI,Depends,status
from database import Base,engine,get_db
from sqlalchemy.orm import Session
from service_hotel import create_room,get_all
from schema import RoomCreateDTO

app = FastAPI(
    title="Hotel Management"
)

Base.metadata.create_all(bind=engine)

@app.get("/rooms",status_code=status.HTTP_200_OK)
def get_all_room(db:Session = Depends(get_db)):
    return get_all(db)

@app.post("/rooms",status_code=status.HTTP_201_CREATED)
def add_room(room: RoomCreateDTO,db:Session = Depends(get_db)):
    return create_room(db,room)
