import os
import logging
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from api.routes import gateway, monitoring
from middleware.pipelines import SafetyPipelineMiddleware

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="LLM Security Gateway")

# Safety middleware should be inner
app.add_middleware(SafetyPipelineMiddleware)

# CORS middleware should be OUTER. In FastAPI, the LAST added middleware is the OUTERMOST.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def log_headers(request: Request, call_next):
    print(f"\nDEBUG: Incoming Request {request.method} {request.url}")
    print(f"DEBUG: Headers: {dict(request.headers)}")
    response = await call_next(request)
    return response


app.include_router(gateway.router, prefix="/v1")
app.include_router(monitoring.router, prefix="/monitoring")

@app.get("/health")
async def health_check():
    return {"status": "ok"}
