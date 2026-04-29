from fastapi import APIRouter, Depends
from typing import Dict
from dependencies.security import require_admin, UserContext

router = APIRouter()

# Mock in-memory metrics store for real-time monitoring dashboard
METRICS_STORE = {
    "total_requests": 0,
    "blocked_requests": 0,
    "policy_violations": 0,
    "avg_latency_ms": 12,
    "events": []
}

@router.get("/metrics")
async def get_metrics(user: UserContext = Depends(require_admin)) -> Dict:
    """
    Retrieve real-time metrics for the admin dashboard.
    """
    return METRICS_STORE

@router.post("/events")
async def record_event(event: Dict):
    """
    Internal-only sink to record a security event.
    (In real life, restrict this to internal network or validate token).
    """
    METRICS_STORE["events"].append(event)
    METRICS_STORE["events"] = METRICS_STORE["events"][-50:] # keep last 50
    return {"status": "recorded"}
