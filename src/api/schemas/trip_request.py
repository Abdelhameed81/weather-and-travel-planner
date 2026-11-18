from datetime import date
from pydantic import BaseModel, model_validator


class TripRequest(BaseModel):
    city: str
    country: str
    travel_date: date
    return_date: date

    @model_validator(mode="after")
    def validate_dates(self):
        if self.return_date < self.travel_date:
            raise ValueError("return_date must not be earlier than travel_date")

        return self
