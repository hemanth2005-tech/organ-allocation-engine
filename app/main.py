from fastapi import FastAPI
import asyncio
from contextlib import asynccontextmanager
from app.api.hospitals import router as hospitals_router
from app.api.patients import router as patients_router
from app.api.organs import router as organs_router
from app.tasks import expire_organs_worker

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting Organ Allocation Engine...")
    # Start the ticking clock background task
    clock_task = asyncio.create_task(expire_organs_worker())
    
    yield  # The server is running while we yield
    
    print("Shutting down Engine...")
    clock_task.cancel()  # Stop the clock when the server stops

app = FastAPI(
    title="Organ Allocation Engine",
    description="Tier-1 spatial matching and concurrency control system.",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(hospitals_router)
app.include_router(patients_router)
app.include_router(organs_router)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "systems": "online"}
