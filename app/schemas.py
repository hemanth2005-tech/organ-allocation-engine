from pydantic import BaseModel, Field, ConfigDict
from typing import List
from uuid import UUID
from datetime import datetime

# --- Hospital Schemas ---
class HospitalCreate(BaseModel):
    name: str
    latitude: float = Field(..., ge=-90.0, le=90.0)
    longitude: float = Field(..., ge=-180.0, le=180.0)

class HospitalResponse(BaseModel):
    id: UUID
    name: str
    model_config = ConfigDict(from_attributes=True)

# --- Patient Schemas ---
class PatientCreate(BaseModel):
    name: str
    blood_type: str = Field(..., pattern=r'^(A|B|AB|O)[+-]$')
    hla_markers: List[str] = Field(min_length=1)
    urgency_score: int = Field(..., ge=1, le=10)
    hospital_id: UUID

class PatientResponse(PatientCreate):
    id: UUID
    model_config = ConfigDict(from_attributes=True)

# --- Organ Schemas ---
class OrganCreate(BaseModel):
    organ_type: str
    blood_type: str = Field(..., pattern=r'^(A|B|AB|O)[+-]$')
    hla_markers: List[str] = Field(min_length=1)
    source_hospital_id: UUID

class OrganResponse(OrganCreate):
    id: UUID
    harvest_timestamp: datetime
    status: str
    model_config = ConfigDict(from_attributes=True)
