from src.repositories.trip_repository import TripRepository
from src.models.trip import Trip
from src.services.trip_service import TripService

from unittest.mock import MagicMock

def test_add_trip(trip: Trip) -> None:
    mocked_repository = MagicMock(spec=TripRepository)
    mocked_repository.add_trip.return_value = 123

    service = TripService(mocked_repository)
    assert service.add_trip(trip) == 123
    mocked_repository.add_trip.assert_called_once_with(trip)