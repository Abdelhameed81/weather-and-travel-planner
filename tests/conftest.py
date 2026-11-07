from datetime import date

import pytest

from src.models.trip import Trip


@pytest.fixture
def trip() -> Trip:
    return Trip(
        city="Paris",
        country="France",
        travel_date=date(2027, 6, 10),
        return_date=date(2027, 6, 17)
    )