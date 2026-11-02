from src.db_models.database import SessionLocal
from src.db_models.trip_record import TripRecord
from src.models.trip import Trip

class TripRepository:

    def __init__(self, session_factory=SessionLocal):
        self._session_factory = session_factory

    def add(self, trip: Trip) -> int:
        session = self._session_factory()

        try:
            trip_record = TripRecord(
                city=trip.city,
                country=trip.country,
                travel_date=trip.travel_date,
                return_date=trip.return_date
            )
            session.add(trip_record)
            session.commit()
            return trip_record.id
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()