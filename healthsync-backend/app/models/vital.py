from __future__ import annotations
from typing import Optional, Dict, Any
from sqlmodel import SQLModel, Field
from datetime import datetime


class Vital(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(index=True, foreign_key="user.id")
    type: str = Field(index=True)
    value: str
    unit: Optional[str] = None
    metadata_json: Optional[str] = None
    recorded_at: datetime = Field(default_factory=datetime.utcnow)
    created_at: datetime = Field(default_factory=datetime.utcnow)
