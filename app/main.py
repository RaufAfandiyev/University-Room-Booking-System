import logging
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .database import get_db
from .schemas import RoomCreate, RoomOut, BookingCreate, BookingOut
from . import services

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(name)s %(message)s')
logger = logging.getLogger("university-booking")

app = FastAPI(title="University Room Booking API", version="1.0.0",
              description="API for managing university rooms and reservations.")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/rooms", response_model=RoomOut, status_code=status.HTTP_201_CREATED)
def add_room(payload: RoomCreate, db: Session = Depends(get_db)):
    try:
        return services.create_room(db, payload.name, payload.capacity, payload.location)
    except Exception:
        db.rollback()
        logger.exception("Could not create room")
        raise HTTPException(status_code=400, detail="Could not create room; check that its name is unique")

@app.get("/rooms", response_model=list[RoomOut])
def get_rooms(db: Session = Depends(get_db)):
    return services.list_rooms(db)

@app.post("/bookings", response_model=BookingOut, status_code=status.HTTP_201_CREATED)
def add_booking(payload: BookingCreate, db: Session = Depends(get_db)):
    try:
        return services.create_booking(db, payload)
    except services.NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except services.ConflictError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    except Exception:
        db.rollback()
        logger.exception("Could not create booking")
        raise HTTPException(status_code=400, detail="Could not create booking")

@app.get("/bookings", response_model=list[BookingOut])
def get_bookings(db: Session = Depends(get_db)):
    return services.list_bookings(db)

@app.patch("/bookings/{booking_id}/cancel", response_model=BookingOut)
def cancel(booking_id: int, db: Session = Depends(get_db)):
    try:
        return services.cancel_booking(db, booking_id)
    except services.NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
