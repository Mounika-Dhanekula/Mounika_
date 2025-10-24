from sqlmodel import SQLModel, create_engine, Session
from .config import settings

engine = create_engine(settings.sqlite_db, echo=settings.debug)


def init_db() -> None:
    # Import models to ensure they are registered in SQLModel metadata
    from app.models.user import User  # noqa: F401
    from app.models.appointment import Appointment  # noqa: F401
    from app.models.vital import Vital  # noqa: F401
    from app.models.medication import Medication  # noqa: F401

    SQLModel.metadata.create_all(engine)


def get_session() -> Session:
    with Session(engine) as session:
        yield session
