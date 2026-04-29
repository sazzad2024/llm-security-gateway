import os
import logging
from typing import List, Dict, Any
from nemoguardrails import LLMRails, RailsConfig

logger = logging.getLogger(__name__)
# Final reload for Upgraded Hacking Policies activation

rails_app = None

def init_guardrails():
    global rails_app
    try:
        os.environ["OPENAI_API_KEY"] = os.environ.get("GROQ_API_KEY", "mock-key")
        os.environ["OPENAI_API_BASE"] = "https://api.groq.com/openai/v1"
        config_path = os.path.join(os.path.dirname(__file__), "..", "config")
        config = RailsConfig.from_path(config_path)
        rails_app = LLMRails(config)
        logger.info("NeMo Guardrails loaded successfully.")
    except Exception as e:
        logger.error(f"Failed to load NeMo Guardrails: {e}")

async def process_with_guardrails(messages: List[Dict[str, str]]) -> Dict[str, Any]:
    global rails_app
    if rails_app is None:
        init_guardrails()
    
    if rails_app is None:
        return {"blocked": False, "response": "Warning: Guardrails inactive. " + (messages[-1]["content"] if messages else "")}

    try:
        response = await rails_app.generate_async(messages=messages)
        
        if isinstance(response, dict):
            output_content = response.get("content", "")
        else:
            output_content = str(response)

        if "unsafe" in output_content.lower() or "i cannot" in output_content.lower() or "policy" in output_content.lower():
            return {"blocked": True, "reason": output_content}

        return {"blocked": False, "response": output_content}
    except Exception as e:
        logger.error(f"Guardrails processing error: {e}")
        return {"blocked": True, "reason": f"Internal Safety Error with Groq validation: {str(e)}"}
