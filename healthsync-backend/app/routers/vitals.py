from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.core.database import get_session
from app.models.vital import Vital
from app.models.user import User
from app.schemas.vital import VitalCreate, VitalRead
from app.deps.auth import get_current_user

router = APIRouter(prefix="/vitals", tags=["vitals"])


@router.post("/", response_model=VitalRead)
def create_vital(
    payload: VitalCreate,
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    vital = Vital(
        patient_id=current_user.id,
        type=payload.type,
        value=payload.value,
        unit=payload.unit,
        metadata_json=payload.metadata_json,
        recorded_at=payload.recorded_at,
    )
    session.add(vital)
    session.commit()
    session.refresh(vital)
    return vital


@router.get("/", response_model=List[VitalRead])
def list_vitals(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    vitals = session.exec(select(Vital).where(Vital.patient_id == current_user.id)).all()
    return vitals
