from sqlmodel import Field, SQLModel

class Address(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    latitude: float = Field(index=True)
    longitude: float = Field(index=True)
