from datetime import date

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.db_models.base import Base
from src.db_models.trip_record import TripRecord
from src.models.trip import Trip
from src.repositories.trip_repository import TripRepository


def test_add_saves_trip_and_returns_generated_id():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    test_session_local = sessionmaker(bind=engine)
    trip = Trip(
        city="Paris",
        country="France",
        travel_date=date(2027, 6, 10),
        return_date=date(2027, 6, 17)
    )
    repository = TripRepository(session_factory=test_session_local)
    trip_id = repository.add(trip)
    assert trip_id is not None
    assert trip_id > 0
    with test_session_local() as session:
        saved_trip = session.get(TripRecord, trip_id)

        assert saved_trip is not None
        assert saved_trip.city == "Paris"
        assert saved_trip.country == "France"
        assert saved_trip.travel_date == date(2027, 6, 10)
        assert saved_trip.return_date == date(2027, 6, 17)

    engine.dispose()


