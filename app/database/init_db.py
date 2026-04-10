from app.database.base import Base
from app.database.connection import engine
from app.models import post, user


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
