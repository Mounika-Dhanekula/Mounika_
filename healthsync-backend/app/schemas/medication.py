from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class MedicationCreate(BaseModel):
    patient_id: Optional[int] = None  # filled by current patient or set by doctor
    name: str
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    notes: Optional[str] = None


class MedicationRead(BaseModel):
    id: int
    patient_id: int
    prescribed_by_id: int
    name: str
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    notes: Optional[str] = None

    class Config:
        from_attributes = True
