from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, model_validator

class RoomCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    capacity: int = Field(gt=0, le=1000)
    location: str = Field(min_length=2, max_length=150)

class RoomOut(RoomCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class BookingCreate(BaseModel):
    room_id: int
    booked_by: str = Field(min_length=2, max_length=120)
    purpose: str = Field(min_length=3, max_length=250)
    start_at: datetime
    end_at: datetime

    @model_validator(mode="after")
    def validate_time_range(self):
        if self.end_at <= self.start_at:
            raise ValueError("end_at must be later than start_at")
        return self

class BookingOut(BaseModel):
    id: int
    room_id: int
    booked_by: str
    purpose: str
    start_at: datetime
    end_at: datetime
    status: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
