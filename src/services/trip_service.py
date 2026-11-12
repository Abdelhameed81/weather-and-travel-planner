from src.repositories.trip_repository import TripRepository
from src.models.trip import Trip

class TripService:

    def __init__(self, trip_repository: TripRepository) -> None:
        self._trip_repository = trip_repository

    def add_trip(self, trip: Trip) -> int:
        return self._trip_repository.add_trip(trip)