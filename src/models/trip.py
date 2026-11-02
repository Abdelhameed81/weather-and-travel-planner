from datetime import date
from dataclasses import dataclass


@dataclass
class Trip:
    city: str
    country: str
    travel_date: date
    return_date: date
    id: int | None = None

    def __post_init__(self):
        if not isinstance(self.city, str):
            raise TypeError("city must be of type string")
        if self.city.strip() == "":
            raise ValueError("city cannot be empty")
        if not isinstance(self.country, str):
            raise TypeError("country must be of type string")
        if self.country.strip() == "":
            raise ValueError("country cannot be empty")
        if not isinstance(self.travel_date, date):
            raise TypeError("travel_date must be of type date")
        if not isinstance(self.return_date, date):
            raise TypeError("return_date must be of type date")
        if self.travel_date > self.return_date:
            raise ValueError("return_date cannot be earlier than travel_date")
        if isinstance(self.id, bool):
            raise TypeError("id must be of type int, not bool")
        if self.id is not None and not isinstance(self.id, int):
            raise TypeError("id must be of type int or None")
        if self.id is not None and self.id <= 0:
            raise ValueError("id must be a positive value")

