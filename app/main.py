from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.hospitals import router as hospitals_router
from app.api.patients import router as patients_router
from app.api.organs import router as organs_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting Organ Allocation Engine...")
    yield
    print("Shutting down Engine...")

app = FastAPI(
    title="Organ Allocation Engine",
    description="Tier-1 spatial matching and concurrency control system.",
    version="1.0.0",
    lifespan=lifespan
)

# This is the crucial part that adds them to the dashboard!
app.include_router(hospitals_router)
app.include_router(patients_router)
app.include_router(organs_router)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "systems": "online"}
