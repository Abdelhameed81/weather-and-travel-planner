import pytest

from src.exceptions.exceptions import TripNotFoundException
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


def test_add_trip_raises_exception(trip: Trip) -> None:
    mocked_repository = MagicMock(spec=TripRepository)
    mocked_repository.add_trip.side_effect = RuntimeError("Database unavailable")

    service = TripService(mocked_repository)
    with pytest.raises(RuntimeError, match="Database unavailable"):
        service.add_trip(trip)

    mocked_repository.add_trip.assert_called_once_with(trip)


def test_get_trip_by_id(trip: Trip) -> None:
    mocked_repository = MagicMock(spec=TripRepository)
    mocked_repository.get_trip_by_id.return_value = trip

    service = TripService(mocked_repository)
    assert service.get_trip_by_id(1) == trip
    mocked_repository.get_trip_by_id.assert_called_once_with(1)


def test_get_trip_by_id_raises_exception_when_trip_not_found() -> None:
    mocked_repository = MagicMock(spec=TripRepository)
    mocked_repository.get_trip_by_id.side_effect = TripNotFoundException("Trip with id 1 was not found")

    service = TripService(mocked_repository)
    with pytest.raises(TripNotFoundException, match="Trip with id 1 was not found"):
        service.get_trip_by_id(1)
    mocked_repository.get_trip_by_id.assert_called_once_with(1)


def test_get_all_trips(trip: Trip) -> None:
    trips = (trip, trip)
    mocked_repository = MagicMock(spec=TripRepository)
    mocked_repository.get_all_trips.return_value = trips

    service = TripService(mocked_repository)
    assert service.get_all_trips() == trips
    mocked_repository.get_all_trips.assert_called_once()


def test_get_all_trips_returns_empty_tuple_when_no_trips_found() -> None:
    mocked_repository = MagicMock(spec=TripRepository)
    mocked_repository.get_all_trips.return_value = ()

    service = TripService(mocked_repository)
    assert service.get_all_trips() == ()
    mocked_repository.get_all_trips.assert_called_once()


def test_update_trip_delegates_to_repository(trip: Trip) -> None:
    trip.id = 1
    mocked_repository = MagicMock(spec=TripRepository)
    service = TripService(mocked_repository)
    service.update_trip(trip)
    mocked_repository.update_trip.assert_called_once_with(trip)


def test_update_trip_propagates_trip_not_found_exception(trip: Trip) -> None:
    trip.id = 1
    mocked_repository = MagicMock(spec=TripRepository)
    mocked_repository.update_trip.side_effect = TripNotFoundException("Trip with id 1 was not found")

    service = TripService(mocked_repository)
    with pytest.raises(TripNotFoundException, match="Trip with id 1 was not found"):
        service.update_trip(trip)
    mocked_repository.update_trip.assert_called_once_with(trip)


def test_delete_trip(trip: Trip) -> None:
    mocked_repository = MagicMock(spec=TripRepository)
    trip_id = 1
    trip.id = trip_id
    service = TripService(mocked_repository)
    service.delete_trip(trip_id)
    mocked_repository.delete_trip.assert_called_once_with(trip_id)


def test_delete_trip_propagates_trip_not_found_exception(trip: Trip) -> None:
    mocked_repository = MagicMock(spec=TripRepository)
    mocked_repository.delete_trip.side_effect = TripNotFoundException("Trip with id 1 was not found")

    trip_id = 1
    trip.id = trip_id
    service = TripService(mocked_repository)
    with pytest.raises(TripNotFoundException, match="Trip with id 1 was not found"):
        service.delete_trip(trip_id)
    mocked_repository.delete_trip.assert_called_once_with(trip_id)