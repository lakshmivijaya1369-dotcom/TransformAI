
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes import upload, transform, health

app = FastAPI(
    title="TransformAI API",
    description="Backend API for automated content transformation",
    version="1.0.0"
)

# Allow frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(health.router)
app.include_router(upload.router)
app.include_router(transform.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to TransformAI Backend",
        "status": "Running"
    }
