from sqlalchemy import select

from src.db_models.database import SessionLocal
from src.db_models.trip_record import TripRecord
from src.models.trip import Trip
from src.exceptions.exceptions import TripNotFoundException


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


    def get_all(self) -> tuple[Trip, ...]:
        session = self._session_factory()
        try:
            trip_records = session.scalars(select(TripRecord)).all()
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


    def update_trip(self, trip: Trip) -> None:
        self._validate_trip_id(trip.id)

        session = self._session_factory()
        try:
            existing_trip = session.get(TripRecord, trip.id)
            if existing_trip is None:
                raise TripNotFoundException(f"Trip with id {trip.id} was not found")

            if existing_trip.city != trip.city:
                existing_trip.city = trip.city
            if existing_trip.country != trip.country:
                existing_trip.country = trip.country
            if existing_trip.travel_date != trip.travel_date:
                existing_trip.travel_date = trip.travel_date
            if existing_trip.return_date != trip.return_date:
                existing_trip.return_date = trip.return_date

            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()


    def delete_trip(self, trip_id: int) -> None:
        self._validate_trip_id(trip_id)

        session = self._session_factory()
        try:
            existing_trip = session.get(TripRecord, trip_id)
            if existing_trip is None:
                raise TripNotFoundException(f"Trip with id {trip_id} was not found")

            session.delete(existing_trip)
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()


    @staticmethod
    def _validate_trip_id(trip_id: int) -> None:
        if trip_id is None:
            raise ValueError("Invalid trip id")
        if isinstance(trip_id, bool):
            raise TypeError("trip id must be of type int, not bool")
        if not isinstance(trip_id, int):
            raise TypeError("trip id must be of type int")
        if trip_id <= 0:
            raise ValueError("id must be a positive value")