from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.database import get_db
from app.schemas import OrganCreate, OrganResponse
from app.models import Organ, Patient, Hospital
from uuid import UUID

router = APIRouter(prefix="/organs", tags=["Organs"])

@router.post("/", response_model=OrganResponse)
async def register_organ(organ: OrganCreate, db: AsyncSession = Depends(get_db)):
    new_organ = Organ(**organ.model_dump())
    db.add(new_organ)
    await db.commit()
    await db.refresh(new_organ)
    return new_organ

@router.get("/{organ_id}/matches")
async def find_best_matches(organ_id: UUID, db: AsyncSession = Depends(get_db)):
    # 1. Find the organ and the hospital it is currently at
    result = await db.execute(select(Organ).where(Organ.id == organ_id))
    organ = result.scalar_one_or_none()
    if not organ:
        raise HTTPException(status_code=404, detail="Organ not found")
        
    hosp_result = await db.execute(select(Hospital).where(Hospital.id == organ.source_hospital_id))
    organ_hospital = hosp_result.scalar_one()

    # 2. THE MATCHING ALGORITHM
    # Match blood type, calculate distance using PostGIS, sort by urgency then distance
    query = (
        select(
            Patient, 
            Hospital.name.label("hospital_name"),
            (func.ST_Distance(Hospital.location, organ_hospital.location) / 1000).label("distance_km")
        )
        .join(Hospital, Patient.hospital_id == Hospital.id)
        .where(Patient.blood_type == organ.blood_type)
        .order_by(Patient.urgency_score.desc(), func.ST_Distance(Hospital.location, organ_hospital.location))
        .limit(5)
    )
    
    matches = await db.execute(query)
    
    # 3. Format the results
    results = []
    for patient, hosp_name, dist in matches:
        common_hla = set(patient.hla_markers).intersection(set(organ.hla_markers))
        results.append({
            "patient_name": patient.name,
            "hospital": hosp_name,
            "distance_km": round(dist, 2),
            "urgency_score": patient.urgency_score,
            "hla_match_count": len(common_hla)
        })
        
    return {"organ": organ.organ_type, "top_matches": results}
