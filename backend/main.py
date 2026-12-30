"""
AgriDrift AI - FastAPI Application Entry Point.

Run locally:
    uvicorn main:app --reload --host 0.0.0.0 --port 8000
"""

from __future__ import annotations

import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import router

app = FastAPI(
    title="AgriDrift AI — Precision Spray Controller API",
    description=(
        "Hackathon prototype API for ML-based agricultural drone spray parameter prediction, "
        "configurable safety validation, and simplified Lagrangian droplet drift comparison. "
        "NOT a certified real-world pesticide controller."
    ),
    version="1.0.0",
)

# Configurable CORS origins (defaults cover Vite dev server ports)
raw_origins = os.getenv(
    "AGRIDRIFT_CORS_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173,http://127.0.0.1:4173",
)
origins = [o.strip() for o in raw_origins.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "name": "AgriDrift AI API",
        "docs": "/docs",
        "health": "/health",
        "disclaimer": "Simulation / DEMO prototype only — no real drone actuator commands issued.",
    }
