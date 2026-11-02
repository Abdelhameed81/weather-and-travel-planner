from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.db_models.base import Base
from src.db_models.trip_record import TripRecord


DATABASE_DIR = Path(__file__).resolve().parents[2] / "data"
DATABASE_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_URL = f"sqlite:///{DATABASE_DIR / 'weather_travel.db'}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def create_tables() -> None:
    Base.metadata.create_all(bind=engine)