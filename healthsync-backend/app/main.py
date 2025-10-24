from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session
from app.core.config import settings
from app.core.database import init_db, get_session
from app.routers import auth as auth_router
from app.routers import appointments as appointments_router
from app.routers import vitals as vitals_router
from app.routers import medications as medications_router
from app.deps.auth import get_current_user


app = FastAPI(title=settings.app_name, debug=settings.debug)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    init_db()


# Wire routers
app.include_router(auth_router.router)
app.include_router(appointments_router.router)
app.include_router(vitals_router.router)
app.include_router(medications_router.router)


# Additional non-resource endpoints can be added here
