from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class VitalCreate(BaseModel):
    type: str
    value: str
    unit: Optional[str] = None
    metadata_json: Optional[str] = None
    recorded_at: Optional[datetime] = None


class VitalRead(BaseModel):
    id: int
    patient_id: int
    type: str
    value: str
    unit: Optional[str] = None
    metadata_json: Optional[str] = None
    recorded_at: datetime

    class Config:
        from_attributes = True
