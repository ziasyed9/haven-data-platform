from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import date

class Listing(BaseModel):
    """
    Canonical real estate listing model using Pydantic v2.
    All fields are validated to ensure clean data.
    """

    # Required identifiers
    listing_id: str = Field(..., min_length=1)  # Unique ID from the source
    source: str = Field(..., min_length=1)      # Source: API, CSV, JSON

    # Address information
    address: str
    city: Optional[str]
    province: Optional[str]
    postal_code: Optional[str]

    # Property details
    price: Optional[float] = Field(None, ge=0)      # Must be non-negative
    bedrooms: Optional[int] = Field(None, ge=0)
    bathrooms: Optional[float] = Field(None, ge=0)
    square_feet: Optional[int] = Field(None, ge=0)

    property_type: Optional[str]                     # e.g., Condo, House
    listing_date: Optional[date]                    # When listed
    status: Optional[str]                            # Active, Sold, Pending

    # Geolocation
    latitude: Optional[float]
    longitude: Optional[float]

    # Pydantic v2 field validators
    @field_validator("latitude")
    def latitude_range(cls, v):
        if v is not None and not -90 <= v <= 90:
            raise ValueError("Latitude must be between -90 and 90")
        return v

    @field_validator("longitude")
    def longitude_range(cls, v):
        if v is not None and not -180 <= v <= 180:
            raise ValueError("Longitude must be between -180 and 180")
        return v
