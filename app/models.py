from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from sqlalchemy.orm import relationship
from geoalchemy2 import Geography
from app.database import Base
import uuid
from datetime import datetime, timezone

class Hospital(Base):
    __tablename__ = "hospitals"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    location = Column(Geography(geometry_type='POINT', srid=4326), nullable=False)
    
    patients = relationship("Patient", back_populates="hospital")
    organs = relationship("Organ", back_populates="hospital")

class Patient(Base):
    __tablename__ = "patients"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    blood_type = Column(String(3), nullable=False)
    hla_markers = Column(ARRAY(String), nullable=False)
    urgency_score = Column(Integer, nullable=False)
    hospital_id = Column(UUID(as_uuid=True), ForeignKey("hospitals.id"), nullable=False)
    
    hospital = relationship("Hospital", back_populates="patients")

class Organ(Base):
    __tablename__ = "organs"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organ_type = Column(String, nullable=False)
    blood_type = Column(String(3), nullable=False)
    hla_markers = Column(ARRAY(String), nullable=False)
    harvest_timestamp = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    status = Column(String, default="Available")
    source_hospital_id = Column(UUID(as_uuid=True), ForeignKey("hospitals.id"), nullable=False)
    hospital = relationship("Hospital", back_populates="organs")
