import re
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

class SafetyPipelineMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        # Mock PII simple regex checks
        self.pii_pattern = re.compile(r'\b\d{3}-\d{2}-\d{4}\b') # SSN pattern
        self.credit_card_pattern = re.compile(r'\b(?:\d{4}[ -]?){3}\d{4}\b')

    async def dispatch(self, request: Request, call_next):
        
        # We only inspect requests with body payloads destined for LLM completions
        if request.url.path.endswith("/chat/completions") and request.method == "POST":
            # Stream the body in order to inspect it without consuming the stream permanently
            body = await request.body()
            
            # Since request body can only be read once, we must replace it for the next handler
            async def receive():
                return {"type": "http.request", "body": body}
            request._receive = receive
            
            body_str = body.decode('utf-8')
            
            # Very basic fast synchronous hallucination/PII heuristic
            if self.pii_pattern.search(body_str) or self.credit_card_pattern.search(body_str):
                return JSONResponse(
                    status_code=400,
                    content={"error": "PII Detected and blocked by local middleware. Request rejected."}
                )
        
        response = await call_next(request)
        return response
