import os
import sys
import json
import logging
from typing import Optional, List, Dict, Any
from fastapi import FastAPI, HTTPException, Header, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

# Add current folder to sys.path to ensure local imports are resolved correctly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import databases
from agents_db import get_matching_agents, AGENTS
from mock_data import generate_offline_recommendation, DESTINATIONS

app = FastAPI(
    title="AI Travel Agent & Recommender API",
    description="Backend API serving personalized travel recommendations and conversational assistance",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock User Database
USER_DB = {
    "admin": "password123",
    "traveler": "explore"
}

# In-memory tracking of active tokens
ACTIVE_TOKENS = set()

# API Request/Response Models
class LoginRequest(BaseModel):
    username: str
    password: str

class TravelPlanRequest(BaseModel):
    duration: int
    budget: str
    vibe: str
    travel_party: str
    interests: Optional[str] = ""
    api_key: Optional[str] = None

class ChatMessage(BaseModel):
    role: str # "user" or "model" / "assistant"
    content: str

class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage]
    destination: Optional[str] = None
    vibe: Optional[str] = None
    budget: Optional[str] = None
    api_key: Optional[str] = None

# Initialize Gemini API
def get_gemini_client(api_key: Optional[str] = None):
    # Try user key first, then env variable
    key = api_key or os.environ.get("GEMINI_API_KEY")
    if not key:
        return None
    try:
        import google.generativeai as genai
        genai.configure(api_key=key)
        return genai
    except Exception as e:
        logger.error(f"Error configuring Gemini client: {e}")
        return None

# Dependency to check session authentication
def verify_token(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Authentication token missing")
    token = authorization.replace("Bearer ", "")
    if token not in ACTIVE_TOKENS:
        raise HTTPException(status_code=401, detail="Invalid or expired authentication token")
    return token

# Endpoints
@app.post("/api/login")
async def login(credentials: LoginRequest):
    username = credentials.username
    password = credentials.password
    if username in USER_DB and USER_DB[username] == password:
        # Simple simulated session token
        token = f"token_{username}_{hash(password)}"
        ACTIVE_TOKENS.add(token)
        return {"status": "success", "token": token, "username": username}
    raise HTTPException(status_code=401, detail="Invalid username or password")

@app.post("/api/recommend")
async def recommend_travel(request: TravelPlanRequest, token: str = Depends(verify_token)):
    logger.info(f"Recommendation request: {request.vibe} vibe, {request.budget} budget, {request.duration} days")
    
    # Try Online Mode with Gemini if API key is available
    gemini = get_gemini_client(request.api_key)
    if gemini:
        try:
            model = gemini.GenerativeModel('gemini-1.5-flash', 
                generation_config={"response_mime_type": "application/json"})
            
            prompt = f"""
            You are an expert AI Travel Agent. Create a highly detailed and customized travel recommendation for the following parameters:
            - Destination Vibe: {request.vibe}
            - Budget Level: {request.budget}
            - Travel Duration: {request.duration} days
            - Travel Party: {request.travel_party}
            - Specific Interests: {request.interests if request.interests else 'General travel and discovery'}

            Select the single best worldwide destination matching these parameters.
            Return your response ONLY as a JSON object with the exact keys below. Do NOT wrap the JSON in markdown code blocks or triple backticks.

            JSON structure:
            {{
                "destination": "City Name or Region Name",
                "country": "Country Name",
                "tagline": "A short, catchy, inspirational tagline (1 sentence)",
                "description": "A detailed 2-3 sentence overview describing why this destination is perfect for their vibe and interests",
                "best_time": "The best season or months to visit",
                "cuisine": [
                    {{"name": "Dish 1", "desc": "Appetizing 1-sentence description of the dish"}},
                    {{"name": "Dish 2", "desc": "Appetizing 1-sentence description of the dish"}},
                    {{"name": "Dish 3", "desc": "Appetizing 1-sentence description of the dish"}}
                ],
                "packing": ["Item 1", "Item 2", "Item 3", "Item 4"],
                "total_cost": estimated_total_cost_in_usd_as_integer,
                "cost_breakdown": {{
                    "Accommodation": percentage_integer,
                    "Dining": percentage_integer,
                    "Sightseeing": percentage_integer,
                    "Transport": percentage_integer
                }},
                "itinerary": [
                    {{
                        "day": 1,
                        "title": "Day Theme",
                        "activities": [
                            "Activity 1 (Morning)",
                            "Activity 2 (Midday)",
                            "Activity 3 (Afternoon)",
                            "Activity 4 (Evening)"
                        ]
                    }}
                ]
            }}
            Make sure you output exactly {request.duration} days in the "itinerary" array, matching the requested duration. Ensure percentages in cost_breakdown sum to exactly 100.
            """
            
            logger.info("Calling Gemini API for recommendation...")
            response = model.generate_content(prompt)
            result = json.loads(response.text.strip())
            
            # Match travel agents based on vibe & budget
            matching_agents = get_matching_agents(request.vibe, request.budget)
            result["agents"] = matching_agents
            result["mode"] = "online"
            
            return result
        except Exception as e:
            logger.error(f"Gemini API Recommendation failed: {e}. Falling back to offline mode.")
            # Fall back to offline mode on exception
            pass

    # Offline Mode (Fallback / Simulation)
    logger.info("Using offline recommendation simulation...")
    result = generate_offline_recommendation(request.vibe, request.budget, request.duration)
    result["agents"] = get_matching_agents(request.vibe, request.budget)
    result["mode"] = "offline"
    return result

@app.post("/api/chat")
async def chat_assistant(request: ChatRequest, token: str = Depends(verify_token)):
    logger.info(f"Chat request with message: '{request.message}'")
    
    # Try Online Mode with Gemini if API key is available
    gemini = get_gemini_client(request.api_key)
    if gemini:
        try:
            model = gemini.GenerativeModel('gemini-1.5-flash')
            
            # Format system prompt context
            context = "You are a professional, enthusiastic, and helpful AI Travel Agent assistant. "
            if request.destination:
                context += f"The user is planning a trip to {request.destination} (Vibe: {request.vibe}, Budget: {request.budget}). "
            context += "Help answer their questions, suggest adjustments to their itinerary, give packing recommendations, or offer cultural tips. Keep responses warm and concise (1-3 paragraphs maximum)."
            
            # Format Gemini history
            gemini_history = []
            # We add context as a system instruction or prepend it to the first message
            first = True
            for msg in request.history:
                role = "user" if msg.role == "user" else "model"
                content = msg.content
                if first and role == "user":
                    content = f"[System Context: {context}]\n\n{content}"
                    first = False
                gemini_history.append({"role": role, "parts": [content]})
            
            # Create chat and send
            chat = model.start_chat(history=gemini_history[:-1])
            logger.info("Calling Gemini API for chat response...")
            response = chat.send_message(request.message)
            
            return {"reply": response.text, "mode": "online"}
        except Exception as e:
            logger.error(f"Gemini API Chat failed: {e}. Falling back to offline simulator.")
            pass
            
    # Offline Mode Chat Simulation
    msg = request.message.lower()
    dest = request.destination or "their destination"
    
    # Simple smart keyword checking for simulator
    if "pack" in msg or "clothes" in msg or "wear" in msg:
        reply = f"For your trip to {dest}, I highly recommend packing lightweight layers, comfortable walking shoes, and any specific gear based on the activities we planned. Don't forget travel adapters and insect repellent if you are heading into nature! Would you like a detailed checklist?"
    elif "food" in msg or "eat" in msg or "cuisine" in msg or "dish" in msg:
        reply = f"Food is one of the best parts of traveling to {dest}! Make sure to visit local markets, ask residents for their favorite neighborhood spots, and try the traditional specialties. Trying street food is also a fantastic way to experience the local culinary culture on a budget!"
    elif "itinerary" in msg or "schedule" in msg or "day" in msg:
        reply = f"We can absolutely adjust your itinerary for {dest}! Tell me what you'd like to add or remove (e.g., more museum time, relaxation days, or adventure sports), and I will help you balance the daily schedule."
    elif "agent" in msg or "human" in msg or "expert" in msg:
        reply = "You can consult one of our matched expert human travel agents listed on the 'Agent Matchmaker' tab! They can book flights, unlock VIP hotel perks, and provide 24/7 support during your trip. Just click 'Request Consultation' on their profile card."
    elif "hello" in msg or "hi" in msg:
        reply = f"Hello! I am your AI Travel Assistant. How can I help you customize your dream trip to {dest} today?"
    else:
        reply = f"That sounds like a great question! For a trip to {dest}, planning ahead is key. If you plug in a Gemini API key in the Settings, I can give you highly specific answers about local transport options, hidden gems, cost saving tips, and safety advisories. What else can I help you discover?"
        
    return {"reply": reply, "mode": "offline"}

@app.get("/api/agents")
async def get_agents(vibe: Optional[str] = None, budget: Optional[str] = None, token: str = Depends(verify_token)):
    if vibe and budget:
        return get_matching_agents(vibe, budget)
    return AGENTS

# Health check / status endpoint
@app.get("/api/health")
async def health_check():
    has_env_key = "GEMINI_API_KEY" in os.environ
    return {
        "status": "online",
        "gemini_configured_in_backend": has_env_key,
        "supported_destinations": list(DESTINATIONS.keys())
    }

# Serving the Frontend files statically
# We will check if the frontend directory exists and mount it
frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))

@app.get("/")
async def read_index():
    index_path = os.path.join(frontend_dir, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "AI Travel Agent Recommender Backend is running. Frontend folder is missing."}

# Mount static files (style.css, app.js, etc.)
if os.path.exists(frontend_dir):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
else:
    logger.warning(f"Frontend directory not found at {frontend_dir}")
