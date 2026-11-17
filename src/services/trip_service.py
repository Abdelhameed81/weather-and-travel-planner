from ast import Tuple

from src.exceptions.exceptions import TripNotFoundException
from src.repositories.trip_repository import TripRepository
from src.models.trip import Trip

class TripService:

    def __init__(self, trip_repository: TripRepository) -> None:
        self._trip_repository = trip_repository

    def add_trip(self, trip: Trip) -> int:
        return self._trip_repository.add_trip(trip)

    def get_trip_by_id(self, trip_id: int) -> Trip:
        trip = self._trip_repository.get_trip_by_id(trip_id)

        if trip is None:
            raise TripNotFoundException(f"Trip with id {trip_id} was not found")
        return trip

    def get_all_trips(self) -> tuple[Trip,...]:
        return self._trip_repository.get_all_trips()

    def update_trip(self, trip: Trip) -> None:
        self._trip_repository.update_trip(trip)

    def delete_trip(self, trip_id: int) -> None:
        self._trip_repository.delete_trip(trip_id)
