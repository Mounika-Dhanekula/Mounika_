from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class AppointmentCreate(BaseModel):
    doctor_id: int
    patient_id: Optional[int] = None  # only doctors/admins can set
    scheduled_at: datetime
    notes: Optional[str] = None


class AppointmentRead(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    scheduled_at: datetime
    status: str
    notes: Optional[str] = None

    class Config:
        from_attributes = True


class AppointmentStatusUpdate(BaseModel):
    status: str  # scheduled | completed | cancelled
