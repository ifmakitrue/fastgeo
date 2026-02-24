from sqlmodel import SQLModel

class AddressBase(SQLModel):
    name: str
    latitude: float
    longitude: float


class AddressCreate(AddressBase):
    pass


class AddressRead(AddressBase):
    id: int


class AddressUpdate(SQLModel):
    name: str | None = None
    latitude: float | None = None
    longitude: float | None = None


class NearbyAddressSearch(SQLModel):
    latitude: float
    longitude: float
    radius_km: float = 5.0
