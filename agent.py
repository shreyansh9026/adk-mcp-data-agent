import os
import json
import subprocess
import google.generativeai as genai
from typing import Optional

# Setup genai API key
def setup_agent():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("Missing GOOGLE_API_KEY environment variable")
    genai.configure(api_key=api_key)

# The MCP Tool wrapper exposed to the agent
def fetch_employee_from_mcp(employee_id: int) -> dict:
    """Retrieve structured employee data from the external HR system via MCP.
    
    Args:
        employee_id: The ID of the employee (1, 2, or 3).
    """
    try:
        # Wrap the function call in an external CLI invocation 
        # to connect dynamically using MCP protocol
        args_str = json.dumps({"employee_id": employee_id})
        
        # We invoke the MCP client helper which talks stdio with mcp_server.py
        result = subprocess.run(
            ["python", "mcp_client.py", "get_employee", args_str],
            capture_output=True,
            text=True,
            check=True
        )
        return json.loads(result.stdout.strip())
    except Exception as e:
        return {"error": f"MCP Tool failed: {e}"}

# Expose function to Gemini
mcp_tools = [fetch_employee_from_mcp]

def process_chat(prompt: str) -> dict:
    """Send prompt to the AI agent and evaluate response."""
    # Ensure init
    setup_agent()
    
    # Init Gemini with a universally available model
    model = genai.GenerativeModel('gemini-2.5-flash', tools=mcp_tools)
    
    try:
        # We start a chat, it automatically invokes tools and provides context back!
        chat = model.start_chat(enable_automatic_function_calling=True)
        response = chat.send_message(prompt)
        
        return {
            "success": True,
            "response": response.text
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
