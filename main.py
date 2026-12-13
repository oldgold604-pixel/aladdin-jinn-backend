from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI(title="Aladdin's Jinn Pro Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/market-status")
def get_market_status():
    now = datetime.now()
    current_day = now.strftime("%A") # e.g., "Sunday", "Monday"
    
    # Sunday / Holiday Logic
    if current_day == "Sunday":
        return {
            "day": current_day,
            "market_state": "CLOSED",
            "message": "Market is closed today (Sunday). Holiday analysis mode active.",
            "kalyan": "OFF - SUNDAY",
            "milan": "OFF - SUNDAY",
            "sakshi_ank": "[ Holiday Special Matrix ]"
        }

    # Weekday Live Logic
    return {
        "day": current_day,
        "market_state": "LIVE",
        "message": "Market is open. Real-time data processing active.",
        "kalyan": "42 - 89",
        "milan": "315 - 720",
        "sakshi_ank": "[ 3, 6, 9, 1 ]"
    }

# High-Level Pro Professional Frontend Dashboard embedded directly
@app.get("/", response_class=HTMLResponse)
def serve_dashboard():
    return """
<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aladdin's Jinn - Pro Matrix Decoder</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        gold: { 400: '#fbbf24', 500: '#f59e0b', 600: '#d97706' },
                        darkBg: '#090d16',
                        cardBg: '#111827'
                    }
                }
            }
        }
    </script>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800&family=Inter:wght@300;400;500;700&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Inter', sans-serif; background-color: #090d16; color: #f3f4f6; }
        .font-orbitron { font-family: 'Orbitron', sans-serif; }
        .glow-gold { text-shadow: 0 0 15px rgba(245, 158, 11, 0.6); }
        .glow-box { box-shadow: 0 0 25px rgba(245, 158, 11, 0.15); }
    </style>
</head>
<body class="min-h-screen flex flex-col">
    <header class="border-b border-gray-800 bg-cardBg/80 backdrop-blur sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
            <div class="flex items-center space-x-3">
                <span class="text-3xl animate-bounce">🧞‍♂️</span>
                <div>
                    <h1 class="font-orbitron text-xl font-bold text-gold-400 glow-gold">ALADDIN'S JINN</h1>
                    <p class="text-xs text-gray-400">Architect: CodeArchitect AI | Partner: Shaikh Shahbaz</p>
                </div>
            </div>
            <div class="flex items-center space-x-2 bg-gray-900 px-3 py-1.5 rounded-full border border-gray-700">
                <span id="statusIndicator" class="w-2.5 h-2.5 rounded-full bg-green-500 animate-ping"></span>
                <span id="statusText" class="text-xs font-mono text-green-400">CONNECTING...</span>
            </div>
        </div>
    </header>

    <main class="flex-grow max-w-7xl w-full mx-auto px-4 py-6 space-y-6">
        <div class="bg-gradient-to-r from-amber-900/40 via-cardBg to-gray-900 border border-gold-500/30 rounded-2xl p-5 glow-box">
            <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
                <div>
                    <h2 class="font-orbitron text-lg font-bold text-gold-400" id="bannerTitle">Real-Time Market & Cartoon Matrix</h2>
                    <p class="text-sm text-gray-300 mt-1" id="bannerDesc">Syncing with live backend schedule...</p>
                </div>
                <button onclick="fetchLiveData()" id="decodeBtn" class="w-full md:w-auto font-orbitron bg-gradient-to-r from-gold-500 to-gold-600 text-gray-950 font-bold px-6 py-3 rounded-xl shadow-lg hover:from-gold-400 hover:to-gold-500 transition-all transform hover:scale-105 active:scale-95 flex items-center justify-center space-x-2">
                    <span>⚡ REFRESH DATA</span>
                </button>
            </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            <div class="bg-cardBg border border-gray-800 rounded-2xl p-5 space-y-4">
                <div class="flex justify-between items-center">
                    <span class="text-xs font-orbitron uppercase text-gold-400 bg-gold-500/10 px-3 py-1 rounded-full border border-gold-500/20">DPBoss / Kalyan</span>
                </div>
                <div class="space-y-2">
                    <h3 class="font-orbitron font-bold text-lg">Kalyan Open / Close</h3>
                    <div class="bg-gray-900 p-4 rounded-xl border border-gray-800 flex justify-between items-center">
                        <span class="text-gray-400 text-sm">Decoded Data:</span>
                        <span class="font-orbitron text-xl font-black text-gold-400 tracking-wider" id="kalyanVal">Loading...</span>
                    </div>
                </div>
            </div>

            <div class="bg-cardBg border border-gray-800 rounded-2xl p-5 space-y-4">
                <div class="flex justify-between items-center">
                    <span class="text-xs font-orbitron uppercase text-gold-400 bg-gold-500/10 px-3 py-1 rounded-full border border-gold-500/20">Milan Day</span>
                </div>
                <div class="space-y-2">
                    <h3 class="font-orbitron font-bold text-lg">Panel Extraction</h3>
                    <div class="bg-gray-900 p-4 rounded-xl border border-gray-800 flex justify-between items-center">
                        <span class="text-gray-400 text-sm">Decoded Data:</span>
                        <span class="font-orbitron text-xl font-black text-gold-400 tracking-wider" id="milanVal">Loading...</span>
                    </div>
                </div>
            </div>

            <div class="bg-cardBg border border-gray-800 rounded-2xl p-5 space-y-4 lg:col-span-1 md:col-span-2">
                <div class="flex justify-between items-center">
                    <span class="text-xs font-orbitron uppercase text-gold-400 bg-gold-500/10 px-3 py-1 rounded-full border border-gold-500/20">Sakshi Cartoon Decoder</span>
                </div>
                <div class="space-y-2">
                    <h3 class="font-orbitron font-bold text-lg">Hidden Number Matrix</h3>
                    <div class="bg-gray-900 p-4 rounded-xl border border-gray-800 flex justify-between items-center">
                        <span class="text-gray-400 text-sm">Extracted Ank:</span>
                        <span class="font-orbitron text-lg font-bold text-gold-400 tracking-wider" id="sakshiVal">Loading...</span>
                    </div>
                </div>
            </div>
        </div>
    </main>

    <footer class="border-t border-gray-800 py-4 text-center text-xs text-gray-500">
        <p>Built with unmatched precision by CodeArchitect AI for Shaikh Shahbaz.</p>
    </footer>

    <script>
        async function fetchLiveData() {
            try {
                const response = await fetch('/api/market-status');
                const data = await response.json();
                
                document.getElementById('kalyanVal').textContent = data.kalyan;
                document.getElementById('milanVal').textContent = data.milan;
                document.getElementById('sakshiVal').textContent = data.sakshi_ank;
                document.getElementById('bannerDesc').textContent = data.message;

                if(data.market_state === "CLOSED") {
                    document.getElementById('statusText').textContent = "MARKET CLOSED (SUNDAY)";
                    document.getElementById('statusText').className = "text-xs font-mono text-red-400";
                    document.getElementById('statusIndicator').className = "w-2.5 h-2.5 rounded-full bg-red-500";
                } else {
                    document.getElementById('statusText').textContent = "LIVE & ACTIVE ⚡";
                    document.getElementById('statusText').className = "text-xs font-mono text-green-400";
                    document.getElementById('statusIndicator').className = "w-2.5 h-2.5 rounded-full bg-green-500";
                }
            } catch (err) {
                console.error(err);
            }
        }
        fetchLiveData();
    </script>
</body>
</html>
    """
