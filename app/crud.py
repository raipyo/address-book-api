from sqlalchemy.orm import Session
from .models import Address
from .schemas import AddressCreate, AddressUpdate
from .utils import haversine_distance

def create_address(db: Session, address: AddressCreate):
    db_address = Address(**address.dict())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    return db_address

def get_address(db: Session, address_id: int):
    return db.query(Address).filter(Address.id == address_id).first()

def delete_address(db: Session, address_id: int):
    address = get_address(db, address_id)
    if address:
        db.delete(address)
        db.commit()
    return address

def update_address(db: Session, address_id: int, address: AddressUpdate):
    db_address = get_address(db, address_id)
    if not db_address:
        return None
    for key, value in address.dict().items():
        setattr(db_address, key, value)
    db.commit()
    db.refresh(db_address)
    return db_address

def get_addresses_within_distance(db, lat, lon, distance_km):
    results = []
    addresses = db.query(Address).all()
    for addr in addresses:
        dist = haversine_distance(lat, lon, addr.latitude, addr.longitude)
        if dist <= distance_km:
            results.append(addr)
    return results