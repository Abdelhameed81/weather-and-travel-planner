from src.db_models.database import SessionLocal
from src.db_models.trip_record import TripRecord
from src.models.trip import Trip

class TripRepository:

    def __init__(self, session_factory=SessionLocal):
        self._session_factory = session_factory

    @staticmethod
    def _convert_trip_record_to_trip(trip_record: TripRecord) -> Trip:
        return Trip(
            city=trip_record.city,
            country=trip_record.country,
            travel_date=trip_record.travel_date,
            return_date=trip_record.return_date,
            id=trip_record.id
        )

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


    def get_by_id(self, trip_id: int) -> Trip | None:
        session = self._session_factory()
        try:
            trip_record = session.get(TripRecord, trip_id)
            if trip_record is not None:
                return self._convert_trip_record_to_trip(trip_record)
            return None
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()


    def get_all(self) -> tuple[Trip,...]:
        session = self._session_factory()
        try:
            trip_records = session.query(TripRecord).all()
            trips = [
                self._convert_trip_record_to_trip(trip_record)
                for trip_record in trip_records
            ]
            return tuple(trips)
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
