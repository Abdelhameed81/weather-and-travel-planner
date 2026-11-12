from datetime import date

from collections.abc import Generator

import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.db_models.base import Base

from src.models.trip import Trip
from src.repositories.trip_repository import TripRepository
from src.services.trip_service import TripService


@pytest.fixture
def trip() -> Trip:
    return Trip(
        city="Paris",
        country="France",
        travel_date=date(2027, 6, 10),
        return_date=date(2027, 6, 17)
    )


@pytest.fixture
def session_factory() -> Generator[sessionmaker, None, None]:
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    yield sessionmaker(bind=engine)
    engine.dispose()

@pytest.fixture
def repository(session_factory: sessionmaker) -> TripRepository:
    return TripRepository(session_factory=session_factory)

@pytest.fixture
def service(repository: TripRepository) -> TripService:
    return TripService(repository)