from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from app.core.database import get_session
from app.models.appointment import Appointment
from app.models.user import User
from app.schemas.appointment import (
    AppointmentCreate,
    AppointmentRead,
    AppointmentStatusUpdate,
)
from app.deps.auth import get_current_user

router = APIRouter(prefix="/appointments", tags=["appointments"])


@router.post("/", response_model=AppointmentRead)
def create_appointment(
    payload: AppointmentCreate,
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    patient_id = payload.patient_id or current_user.id

    if current_user.role == "patient":
        if payload.patient_id and payload.patient_id != current_user.id:
            raise HTTPException(status_code=403, detail="Patients can only create for self")
        if payload.doctor_id == current_user.id:
            raise HTTPException(status_code=400, detail="Patient cannot set self as doctor")

    appt = Appointment(
        patient_id=patient_id,
        doctor_id=payload.doctor_id,
        scheduled_at=payload.scheduled_at,
        notes=payload.notes,
    )
    session.add(appt)
    session.commit()
    session.refresh(appt)
    return appt


@router.get("/", response_model=List[AppointmentRead])
def list_appointments(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    query = select(Appointment)
    if current_user.role == "patient":
        query = query.where(Appointment.patient_id == current_user.id)
    elif current_user.role == "doctor":
        query = query.where(Appointment.doctor_id == current_user.id)
    appts = session.exec(query).all()
    return appts


@router.patch("/{appointment_id}/status", response_model=AppointmentRead)
def update_status(
    appointment_id: int,
    payload: AppointmentStatusUpdate,
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    appt = session.get(Appointment, appointment_id)
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")

    if current_user.role == "patient" and appt.patient_id != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")
    if current_user.role == "doctor" and appt.doctor_id != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")

    if payload.status not in {"scheduled", "completed", "cancelled"}:
        raise HTTPException(status_code=400, detail="Invalid status")

    appt.status = payload.status
    session.add(appt)
    session.commit()
    session.refresh(appt)
    return appt
