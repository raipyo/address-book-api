from pydantic import BaseModel, Field

class AddressBase(BaseModel):
    name: str
    street: str
    city: str
    latitude: float = Field(..., ge=-90, le=90) # max -90 → South Pole | max 90 → North Pole :: from Equator
    longitude: float = Field(..., ge=-180, le=180)  # max -180 → East | max 180 → West :: from Prime Meridian

class AddressCreate(AddressBase):
    pass

class AddressUpdate(AddressBase):
    pass

class AddressResponse(AddressBase):
    id: int

    class Config:
        from_attributes = True