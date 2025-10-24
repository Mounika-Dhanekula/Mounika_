from __future__ import annotations
from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import datetime


class Appointment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(index=True, foreign_key="user.id")
    doctor_id: int = Field(index=True, foreign_key="user.id")
    scheduled_at: datetime
    status: str = Field(default="scheduled", index=True)  # scheduled | completed | cancelled
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
