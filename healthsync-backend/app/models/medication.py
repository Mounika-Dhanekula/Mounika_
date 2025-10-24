from __future__ import annotations
from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import datetime


class Medication(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(index=True, foreign_key="user.id")
    prescribed_by_id: int = Field(index=True, foreign_key="user.id")
    name: str
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
