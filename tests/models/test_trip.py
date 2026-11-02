from datetime import date, timedelta

import pytest

from src.models.trip import Trip


@pytest.mark.parametrize("city, country, travel_date, return_date, expected_exception",
                         [
                             pytest.param(
                                 "London",
                                 "UK",
                                 date.today(),
                                 date.today() + timedelta(days=5),
                                 None,
                                 id="A valid destination is created successfully"),
                             pytest.param(
                                 "",
                                 "UK",
                                 date.today(),
                                 date.today() + timedelta(days=5),
                                 ValueError,
                                 id="An empty city is rejected",
                             ),
                             pytest.param(
                                 "London",
                                 "  ",
                                 date.today(),
                                 date.today(),
                                 ValueError,
                                 id="A whitespace-only country is rejected"),
                             pytest.param(
                                 1,
                                 "UK",
                                 date.today(),
                                 date.today() + timedelta(days=3),
                                 TypeError,
                                 id="An invalid type is rejected for the city field",
                             ),
                             pytest.param(
                                 "London",
                                 1,
                                 date.today(),
                                 date.today() + timedelta(days=3),
                                 TypeError,
                                 id="An invalid type is rejected for the country field",
                             ),
                             pytest.param(
                                 "London",
                                 "UK",
                                 "today",
                                 date.today() + timedelta(days=3),
                                 TypeError,
                                 id="An invalid type is rejected for the travel date field",
                             ),
                             pytest.param(
                                 "London",
                                 "UK",
                                 date.today(),
                                 "tomorrow",
                                 TypeError,
                                 id="An invalid type is rejected for the return date field",
                             ),
                             pytest.param(
                                 "London",
                                 "UK",
                                 date.today(),
                                 date.today() - timedelta(days=1),
                                 ValueError,
                                 id="A return date before the travel date is rejected.",
                             ),
                             pytest.param(
                                 "London",
                                 "UK",
                                 date.today(),
                                 date.today(),
                                 None,
                                 id="A same-day trip is accepted")
                         ]
                         )
def test_create_trip(city: str, country: str, travel_date: date, return_date: date,
                     expected_exception: type[Exception] | None) -> None:
    if expected_exception:
        with pytest.raises(expected_exception):
            Trip(city, country, travel_date, return_date)
        return
    trip = Trip(city, country, travel_date, return_date)
    assert isinstance(trip, Trip)
    assert trip.city == city
    assert trip.country == country
    assert trip.travel_date == travel_date
    assert trip.return_date == return_date


@pytest.mark.parametrize("trip_id, expected_exception", [
    pytest.param(None, None, id="id=None"),
    pytest.param(1, None, id="id=1"),
    pytest.param(0, ValueError, id="id=0"),
    pytest.param(-1, ValueError, id="id=-1"),
    pytest.param("1", TypeError, id="id=\"1\""),
    pytest.param(True, TypeError, id="True"),
    pytest.param(False, TypeError, id="False")
])
def test_trip_id_validation(trip_id: object, expected_exception: type[Exception] | None) -> None:
    if expected_exception:
        with pytest.raises(expected_exception):
            Trip("city", "country", date.today(), date.today()+timedelta(days=3), trip_id)
        return
    trip = Trip("city", "country", date.today(), date.today()+timedelta(days=3), trip_id)
    assert trip.id == trip_id
