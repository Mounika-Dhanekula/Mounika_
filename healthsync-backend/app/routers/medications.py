from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from app.core.database import get_session
from app.models.medication import Medication
from app.models.user import User
from app.schemas.medication import MedicationCreate, MedicationRead
from app.deps.auth import get_current_user

router = APIRouter(prefix="/medications", tags=["medications"])


@router.post("/", response_model=MedicationRead)
def create_medication(
    payload: MedicationCreate,
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    patient_id = payload.patient_id or current_user.id

    if current_user.role == "patient" and patient_id != current_user.id:
        raise HTTPException(status_code=403, detail="Patients can only add their own medications")

    med = Medication(
        patient_id=patient_id,
        prescribed_by_id=current_user.id,
        name=payload.name,
        dosage=payload.dosage,
        frequency=payload.frequency,
        start_date=payload.start_date,
        end_date=payload.end_date,
        notes=payload.notes,
    )
    session.add(med)
    session.commit()
    session.refresh(med)
    return med


@router.get("/", response_model=List[MedicationRead])
def list_medications(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    if current_user.role == "patient":
        meds = session.exec(select(Medication).where(Medication.patient_id == current_user.id)).all()
    else:
        meds = session.exec(select(Medication)).all()
    return meds
