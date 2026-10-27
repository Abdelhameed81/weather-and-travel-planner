from datetime import date, timedelta

import pytest

from src.models.destination import Destination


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
def test_create_destination(city: str, country: str, travel_date: date, return_date: date,
                            expected_exception: type[Exception] | None) -> None:
    if expected_exception:
        with pytest.raises(expected_exception):
            Destination(city, country, travel_date, return_date)
        return
    destination = Destination(city, country, travel_date, return_date)
    assert isinstance(destination, Destination)
    assert destination.city == city
    assert destination.country == country
    assert destination.travel_date == travel_date
    assert destination.return_date == return_date
