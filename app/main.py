from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from .schemas import AddressCreate, AddressUpdate, AddressResponse
from .crud import (
    create_address,
    get_address,
    delete_address,
    update_address,
    get_addresses_within_distance,
)
from .logging_config import logger

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Address Book API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/addresses", response_model=AddressResponse)
def create(address: AddressCreate, db: Session = Depends(get_db)):
    logger.info("Creating address")
    return create_address(db, address)

@app.put("/addresses/{address_id}", response_model=AddressResponse)
def update(address_id: int, address: AddressUpdate, db: Session = Depends(get_db)):
    logger.info("Updating address")
    updated = update_address(db, address_id, address)
    if not updated:
        raise HTTPException(status_code=404, detail="Address not found")
    return updated

@app.delete("/addresses/{address_id}")
def delete(address_id: int, db: Session = Depends(get_db)):
    logger.info("Deleting address")
    deleted = delete_address(db, address_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Address not found")
    return {"detail": "Address deleted"}

@app.get("/addresses/nearby", response_model=list[AddressResponse])
def nearby(lat: float, lon: float, distance_km: float, db: Session = Depends(get_db)):
    logger.info("Searching nearby addresses")
    return get_addresses_within_distance(db, lat, lon, distance_km)