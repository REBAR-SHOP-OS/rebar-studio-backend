from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import analyze
import os

# CORS: only allow explicit origins via CORS_ORIGINS (comma-separated env
# var). allow_credentials=True is safe only with explicit origins, never "*".
_cors_origins = [
    o.strip()
    for o in os.environ.get("CORS_ORIGINS", "").split(",")
    if o.strip()
] or [
    # Safe default: the expected frontend origin(s). Adjust in production.
    "http://localhost:3000",
    "http://localhost:5173",
]

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analyze.router, prefix="/analyze")
