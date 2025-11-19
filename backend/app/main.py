"""BDA Studio FastAPI Application"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import init_db
from app.api.v1 import labs, projects, fewshots, testsets, experiments, runs, evaluations

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Big Data Assistant Studio - LLMOps Platform for Data Assistants"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(labs.router, prefix="/api/v1/labs", tags=["Labs"])
app.include_router(projects.router, prefix="/api/v1/projects", tags=["Projects"])
app.include_router(fewshots.router, prefix="/api/v1/fewshots", tags=["FewShots"])
app.include_router(testsets.router, prefix="/api/v1/testsets", tags=["Testsets"])
app.include_router(experiments.router, prefix="/api/v1/experiments", tags=["Experiments"])
app.include_router(runs.router, prefix="/api/v1/runs", tags=["Runs"])
app.include_router(evaluations.router, prefix="/api/v1/evaluations", tags=["Evaluations"])


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running"
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}
