from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from .models import Room, Booking
from .schemas import BookingCreate

class NotFoundError(Exception):
    pass

class ConflictError(Exception):
    pass

def create_room(db: Session, name: str, capacity: int, location: str) -> Room:
    room = Room(name=name, capacity=capacity, location=location)
    db.add(room)
    db.commit()
    db.refresh(room)
    return room

def list_rooms(db: Session) -> list[Room]:
    return list(db.scalars(select(Room).order_by(Room.id)).all())

def create_booking(db: Session, data: BookingCreate) -> Booking:
    room = db.get(Room, data.room_id)
    if room is None:
        raise NotFoundError("Room not found")

    # Two intervals overlap when existing.start < new.end AND existing.end > new.start.
    # Cancelled bookings do not block a room.
    conflict = db.scalar(
        select(Booking.id).where(
            Booking.room_id == data.room_id,
            Booking.status == "confirmed",
            Booking.start_at < data.end_at,
            Booking.end_at > data.start_at,
        ).limit(1)
    )
    if conflict is not None:
        raise ConflictError("Room is already booked for this time interval")

    booking = Booking(
        room_id=data.room_id,
        booked_by=data.booked_by,
        purpose=data.purpose,
        start_at=data.start_at,
        end_at=data.end_at,
        status="confirmed",
    )
    db.add(booking)
    try:
        db.commit()
    except IntegrityError as exc:
        # PostgreSQL exclusion constraint closes the race between concurrent requests.
        db.rollback()
        raise ConflictError("Room is already booked for this time interval") from exc
    db.refresh(booking)
    return booking

def list_bookings(db: Session) -> list[Booking]:
    return list(db.scalars(select(Booking).order_by(Booking.start_at)).all())

def cancel_booking(db: Session, booking_id: int) -> Booking:
    booking = db.get(Booking, booking_id)
    if booking is None:
        raise NotFoundError("Booking not found")
    if booking.status == "cancelled":
        return booking
    booking.status = "cancelled"
    db.commit()
    db.refresh(booking)
    return booking
