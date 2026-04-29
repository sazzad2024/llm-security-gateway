import os
from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel
from typing import List, Dict, Optional
from dependencies.security import get_current_user, UserContext
from services.nemo_guardrails import process_with_guardrails
from langchain_groq import ChatGroq

router = APIRouter()

brain_model = None
try:
    if os.getenv("GROQ_API_KEY"):
        brain_model = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=os.getenv("GROQ_API_KEY"))
except Exception as e:
    print(f"Failed to initialize Brain LLM: {e}")

class ChatRequest(BaseModel):
    messages: List[Dict[str, str]]
    model: str = "gpt-3.5-turbo"
    temperature: Optional[float] = 0.7

@router.post("/chat/completions")
async def chat_completions(
    request: Request,
    body: ChatRequest,
    user: UserContext = Depends(get_current_user)
):
    # 1. Groq (Small Model) executes semantic validations via NeMo Colang
    guardrails_response = await process_with_guardrails(body.messages)

    if guardrails_response.get("blocked", False) or "I cannot" in guardrails_response.get("response", ""):
        return {
            "id": "chatcmpl-blocked",
            "object": "chat.completion",
            "created": 123456789,
            "model": body.model,
            "choices": [{
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": guardrails_response.get("reason", guardrails_response.get("response", "Safety policy block."))
                },
                "finish_reason": "stop"
            }],
            "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        }


    # 2. Brain LLM fulfills the core generation task if approved
    content = "Mocked unblocked response, but Brain LLM is not configured correctly."
    
    if brain_model:
        try:
            formatted_messages = [(m["role"] if m["role"] != "user" else "human", m["content"]) for m in body.messages]
            brain_response = await brain_model.ainvoke(formatted_messages)
            content = brain_response.content
        except Exception as e:
            content = f"Brain LLM routing error: {str(e)}"

    return {
        "id": "chatcmpl-brain",
        "object": "chat.completion",
        "created": 123456789, # Dummy timestamp
        "model": body.model,
        "choices": [{
            "index": 0,
            "message": {
                "role": "assistant",
                "content": content
            },
            "finish_reason": "stop"
        }],
        "usage": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0
        }
    }

