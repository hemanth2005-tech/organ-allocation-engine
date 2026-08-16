from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas import HospitalCreate, HospitalResponse
from app.models import Hospital

router = APIRouter(prefix="/hospitals", tags=["Hospitals"])

@router.post("/", response_model=HospitalResponse)
async def register_hospital(hospital: HospitalCreate, db: AsyncSession = Depends(get_db)):
    # THE MAGIC: Converting standard coordinates into a PostGIS spatial object
    point = f"POINT({hospital.longitude} {hospital.latitude})"
    
    new_hospital = Hospital(
        name=hospital.name,
        location=point
    )
    
    db.add(new_hospital)
    await db.commit()
    await db.refresh(new_hospital)
    
    return new_hospital
