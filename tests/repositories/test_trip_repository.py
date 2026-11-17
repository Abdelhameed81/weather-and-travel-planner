from datetime import date

import pytest
from sqlalchemy.orm import sessionmaker

from src.db_models.trip_record import TripRecord
from src.models.trip import Trip
from src.repositories.trip_repository import TripRepository
from src.exceptions.exceptions import TripNotFoundException


def test_add_saves_trip_and_returns_generated_id(trip: Trip, session_factory: sessionmaker,
                                                 repository: TripRepository) -> None:
    trip_id = repository.add_trip(trip)
    assert trip_id is not None
    assert trip_id > 0
    with session_factory() as session:
        saved_trip = session.get(TripRecord, trip_id)

        assert saved_trip is not None
        assert saved_trip.city == "Paris"
        assert saved_trip.country == "France"
        assert saved_trip.travel_date == date(2027, 6, 10)
        assert saved_trip.return_date == date(2027, 6, 17)


def test_get_by_id_when_not_found(trip: Trip, repository: TripRepository) -> None:
    with pytest.raises(TripNotFoundException, match="Trip with id 1 was not found"):
        repository.get_trip_by_id(1)


def test_get_by_id_returns_trip_when_found(trip: Trip, repository: TripRepository) -> None:
    trip_id = repository.add_trip(trip)
    retrieved_trip = repository.get_trip_by_id(trip_id)
    assert isinstance(retrieved_trip, Trip)
    assert retrieved_trip is not None
    assert retrieved_trip.id == trip_id
    assert retrieved_trip.city == trip.city
    assert retrieved_trip.country == trip.country
    assert retrieved_trip.travel_date == trip.travel_date
    assert retrieved_trip.return_date == trip.return_date


def test_get_all(trip: Trip, repository: TripRepository) -> None:
    repository.add_trip(trip)
    repository.add_trip(trip)
    trips = repository.get_all_trips()
    assert isinstance(trips, tuple)
    assert all(isinstance(trip_item, Trip) for trip_item in trips)
    assert trips[0].id != trips[1].id
    assert len(trips) == 2
    for trip_item in trips:
        assert trip_item.id is not None
        assert trip_item.id > 0
        assert trip_item.city == trip.city
        assert trip_item.country == trip.country
        assert trip_item.travel_date == trip.travel_date
        assert trip_item.return_date == trip.return_date


def test_get_all_returns_empty_tuple(repository: TripRepository) -> None:
    assert repository.get_all_trips() == ()


def test_get_all_returns_one_trip(trip: Trip, repository: TripRepository) -> None:
    repository.add_trip(trip)
    trips = repository.get_all_trips()
    assert isinstance(trips, tuple)
    assert isinstance(trips[0], Trip)
    assert len(trips) == 1
    assert trips[0].id is not None
    assert trips[0].id > 0
    assert trips[0].city == trip.city
    assert trips[0].country == trip.country
    assert trips[0].travel_date == trip.travel_date
    assert trips[0].return_date == trip.return_date


def test_update_trip_successfully(trip: Trip, repository: TripRepository) -> None:
    trip_id = repository.add_trip(trip)

    added_trip = repository.get_trip_by_id(trip_id)
    assert added_trip is not None

    added_trip.city = "Rome"
    added_trip.country = "Italy"

    repository.update_trip(added_trip)
    updated_trip = repository.get_trip_by_id(trip_id)

    assert updated_trip is not None
    assert updated_trip.id == trip_id
    assert updated_trip.city == "Rome"
    assert updated_trip.country == "Italy"


@pytest.mark.parametrize("trip_id, expected_error", [
    pytest.param(None, ValueError, id="when the trip id is none"),
    pytest.param(True, TypeError, id="when the trip id is boolean"),
    pytest.param(0, ValueError, id="when the trip id is zero"),
    pytest.param(-1, ValueError, id="when the trip id is negative"),
    pytest.param("1", TypeError, id="when the trip id is a string"),
]
                         )
def test_update_trip_when_id_is_invalid(trip: Trip, trip_id: None | bool | int | str,
                                        expected_error:  type[ValueError] | type[TypeError],
                                        repository: TripRepository) -> None:
    trip.id = trip_id
    with pytest.raises(expected_error):
        repository.update_trip(trip)


def test_update_trip_when_not_found(trip: Trip, repository: TripRepository) -> None:
    trip.id = 1
    with pytest.raises(TripNotFoundException):
        repository.update_trip(trip)


def test_delete_trip_successfully(trip: Trip, repository: TripRepository) -> None:
    trip_id = repository.add_trip(trip)
    added_trip = repository.get_trip_by_id(trip_id)
    assert added_trip is not None
    repository.delete_trip(trip_id)
    with pytest.raises(TripNotFoundException, match=f"Trip with id {trip_id} was not found"):
        repository.get_trip_by_id(trip_id)


def test_delete_trip_twice(trip: Trip, repository: TripRepository) -> None:
    trip_id = repository.add_trip(trip)
    added_trip = repository.get_trip_by_id(trip_id)
    assert added_trip is not None
    repository.delete_trip(trip_id)
    with pytest.raises(TripNotFoundException):
        repository.delete_trip(trip_id)
    with pytest.raises(TripNotFoundException):
        repository.delete_trip(trip_id)


@pytest.mark.parametrize("trip_id, expected_error", [
    pytest.param(None, ValueError, id="when the trip id is none"),
    pytest.param(True, TypeError, id="when the trip id is boolean"),
    pytest.param(0, ValueError, id="when the trip id is zero"),
    pytest.param(-1, ValueError, id="when the trip id is negative"),
    pytest.param("1", TypeError, id="when the trip id is a string"),
]
                         )
def test_delete_trip_when_id_is_invalid(trip_id: None | bool | int | str,
                                        expected_error:  type[ValueError] | type[TypeError],
                                        repository: TripRepository) -> None:
    with pytest.raises(expected_error):
        repository.delete_trip(trip_id)


def test_delete_trip_when_not_found(trip: Trip, repository: TripRepository) -> None:
    trip.id = 1
    with pytest.raises(TripNotFoundException):
        repository.delete_trip(trip.id)
