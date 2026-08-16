from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models import Organ, Patient, Hospital
from app.schemas import OrganCreate, OrganResponse
from app.auth import get_current_user, FAKE_DB, verify_password, create_access_token

router = APIRouter(prefix="/organs", tags=["Organs"])

# --- NEW: SECURITY LOGIN ROUTE ---
@router.post("/login", tags=["Security"])
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = FAKE_DB.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    access_token = create_access_token(data={"sub": user["username"]})
    return {"access_token": access_token, "token_type": "bearer"}

# --- UPDATED: SECURED ENDPOINT ---
# Notice we added: current_user: str = Depends(get_current_user)
@router.post("/", response_model=OrganResponse)
async def register_organ(
    organ: OrganCreate, 
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user) # 🔒 LOCKED!
):
    print(f"Action authorized by: {current_user}")
    db_organ = Organ(**organ.model_dump())
    db.add(db_organ)
    await db.commit()
    await db.refresh(db_organ)
    return db_organ

# (We leave the GET routes open so the dashboard can still read data)
@router.get("/{organ_id}/matches")
async def find_matches(organ_id: str, db: AsyncSession = Depends(get_db)):
    # Fetch organ logic
    query = select(Organ).where(Organ.id == organ_id)
    result = await db.execute(query)
    organ = result.scalar_one_or_none()
    
    if not organ or organ.status != 'Available':
        raise HTTPException(status_code=404, detail="Organ not found or expired")

    hospital_query = select(Hospital).where(Hospital.id == organ.source_hospital_id)
    h_result = await db.execute(hospital_query)
    hospital = h_result.scalar_one()

    # Raw PostGIS Match Logic
    sql = """
    SELECT p.id, p.blood_type, p.urgency_status,
           ST_DistanceSphere(h.location, :source_loc) / 1000 AS distance_km
    FROM patients p
    JOIN hospitals h ON p.waitlist_hospital_id = h.id
    WHERE p.status = 'Waiting'
    ORDER BY p.urgency_status DESC, distance_km ASC
    LIMIT 5;
    """
    
    matches = await db.execute(sql, {"source_loc": hospital.location})
    
    results = []
    for row in matches:
        results.append({
            "patient_id": row.id,
            "blood_type": row.blood_type,
            "urgency": row.urgency_status,
            "distance_km": round(row.distance_km, 2)
        })
        
    return {"organ": organ.organ_type, "top_matches": results}
