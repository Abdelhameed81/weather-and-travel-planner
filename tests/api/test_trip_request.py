from datetime import date

import pytest
from pydantic import ValidationError

from src.api.schemas.trip_request import TripRequest

def test_trip_request() -> None:
    trip_request = TripRequest(
        city="New York",
        country="USA",
        travel_date="2027-06-10",
        return_date="2027-06-17"
    )
    assert isinstance(trip_request.travel_date, date)
    assert isinstance(trip_request.return_date, date)
    assert trip_request.city == "New York"
    assert trip_request.country == "USA"
    assert trip_request.travel_date == date(2027, 6, 10)
    assert trip_request.return_date == date(2027, 6, 17)


def test_trip_request_with_invalid_data() -> None:
    with pytest.raises(ValidationError) as exc_info:
        TripRequest(
            city="New York",
            country="USA",
            travel_date="not-a-date",
            return_date="2027-06-17"
        )

    assert exc_info.value.errors()[0]["loc"] == ("travel_date",)


def test_trip_request_with_return_date_earlier_than_travel_date() -> None:
    with pytest.raises(ValidationError, match="return_date must not be earlier than travel_date"):
        TripRequest(
            city="New York",
            country="USA",
            travel_date="2027-06-25",
            return_date="2027-06-17"
        )