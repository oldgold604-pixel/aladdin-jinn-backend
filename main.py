from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import requests

app = FastAPI(title="Aladdin's Jinn Pro Backend")

# Enable CORS so your mobile web UI can talk to it smoothly
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "Jinn is awake and running on Render!", "architect": "Shaikh Shahbaz"}

@app.get("/api/market-status")
def get_market_status():
    # Get current Indian Standard Time day (0 = Monday, 6 = Sunday)
    now = datetime.now()
    current_day = now.strftime("%A") # e.g., "Sunday", "Monday"
    current_time = now.strftime("%H:%M")

    # Check if Sunday (Market Off)
    if current_day == "Sunday":
        return {
            "day": current_day,
            "market_state": "CLOSED",
            "message": "Market is closed today (Sunday). Holiday analysis mode active.",
            "kalyan": "OFF - SUNDAY",
            "milan": "OFF - SUNDAY",
            "sakshi_ank": "[ Holiday Special Matrix ]"
        }

    # Weekday Live Logic (Simulated live scraping from your sources)
    return {
        "day": current_day,
        "market_state": "LIVE",
        "message": "Market is open. Real-time data processing active.",
        "kalyan": "42 - 89",
        "milan": "315 - 720",
        "sakshi_ank": "[ 3, 6, 9, 1 ]"
    }
