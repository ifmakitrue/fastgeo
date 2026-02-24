from fastapi import APIRouter, HTTPException, Query, Path
from sqlmodel import select

from app.database import Session
from app.models.address import Address
from app.routers.address.schema import (
    AddressCreate,
    AddressRead,
    AddressUpdate,
    NearbyAddressSearch,
)
from app.utils.location import get_addresses_within_range

router = APIRouter(prefix='/addresses', tags=['addresses'])

@router.post('/', response_model=AddressRead)
def create_address(new_address: AddressCreate, session: Session):
    address = Address.model_validate(new_address)

    session.add(address)
    session.commit()
    session.refresh(address)
    return address


@router.get('/', response_model=list[AddressRead])
def read_address(session: Session):
    addresses = session.exec(select(Address)).all()

    return addresses


@router.put('/{address_id}', response_model=AddressRead)
def update_address(
    session: Session,
    address_id: int = Path(...),
    new_address: AddressUpdate = ...,
):
    address = session.get(Address, address_id)
    if not address:
        raise HTTPException(status_code=404, detail='Address not found')

    if new_address.name is not None:
        address.name = new_address.name
    if new_address.latitude is not None:
        address.latitude = new_address.latitude
    if new_address.longitude is not None:
        address.longitude = new_address.longitude

    session.add(address)
    session.commit()
    session.refresh(address)
    
    return address


@router.delete('/{address_id}')
def delete_address(session: Session, address_id: int = Path(...)):
    address = session.get(Address, address_id)
    if not address:
        raise HTTPException(status_code=404, detail='Address not found')
    
    session.delete(address)
    session.commit()

    return {'message': f'Address {address_id} deleted successfully'}


@router.get('/nearby')
def get_nearby_addresses(
    session: Session,
    lat: float = Query(...),
    long: float = Query(...),
    radius_km: float = Query(5.0),
):
    '''
        Current logic only applies on smaller datasets.
        Postgis is more recommended on larger datasets.
    '''
    db_addresses = session.query(Address).all()

    nearby = get_addresses_within_range(
        center_lat=lat,
        center_lon=long,
        radius_km=radius_km,
        db_addresses=db_addresses,
    )

    return nearby
