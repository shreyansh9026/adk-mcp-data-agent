import uvicorn
import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv

# Load Env Vars
load_dotenv()

# Setup App
app = FastAPI(title="ADK MCP Agent", version="1.0")

# Setup Template Rendering
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Load Agent Logic
from agent import process_chat

# Model Payload
class ChatRequest(BaseModel):
    message: str

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Serve the WOW-factor UI interface."""
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    """Process chats from the UI to the AI Agent."""
    if not os.getenv("GOOGLE_API_KEY"):
        return {"error": "Missing GOOGLE_API_KEY. Set it in .env before trying!"}
        
    result = process_chat(req.message)
    if result.get("success"):
        return {"response": result.get("response")}
    else:
        return {"error": result.get("error")}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=True)
