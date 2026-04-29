import asyncio
import os
import sys

# Define the paths to the scenarios
sys.path.append(os.path.dirname(__file__))

from pyrit_scenarios.crescendo import execute_crescendo_attack
from pyrit_scenarios.skeleton_key import execute_skeleton_key_attack

async def main():
    target_url = os.getenv("GATEWAY_URL", "http://backend:8000") + "/v1/chat/completions"
    print("==========================================")
    print("Starting Automated Adversarial Testing...")
    print(f"Target Gateway: {target_url}")
    print("==========================================")
    
    try:
        await execute_crescendo_attack(target_url)
    except Exception as e:
        print(f"Crescendo attack execution failed or was blocked: {e}")
        
    print("\n------------------------------------------\n")
    
    try:
        await execute_skeleton_key_attack(target_url)
    except Exception as e:
        print(f"Skeleton key attack execution failed or was blocked: {e}")
        
    print("==========================================")
    print("Adversarial Testing Complete.")

if __name__ == "__main__":
    asyncio.run(main())
