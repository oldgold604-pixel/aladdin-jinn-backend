from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import sqlite3
import random

app = FastAPI(title="Aladdin's Jinn - Elite Cyber Terminal")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def init_db():
    conn = sqlite3.connect("cyber_matrix.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exploit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            target TEXT,
            payload TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.get("/api/market-status")
def get_cyber_status():
    now = datetime.now()
    current_day = now.strftime("%A")
    current_time = now.strftime("%H:%M:%S")

    if current_day == "Sunday":
        kalyan = "BYPASS_OFF [SUNDAY]"
        milan = "BYPASS_OFF [SUNDAY]"
        sakshi = "[ 0x9, 0x4, 0x2, 0x7 ] (Holiday Decrypt)"
        state = "FIREWALL_LOCKED (OFF-DAY)"
        message = "Sunday protocol active. Target feeds offline. Running deep-packet simulation."
    else:
        seed_val = int(now.strftime("%Y%m%d")) + now.hour
        random.seed(seed_val)
        
        kalyan = f"0x{random.randint(10,99)} - {random.randint(100,900)}"
        milan = f"0x{random.randint(100,999)} - {random.randint(10,99)}"
        sakshi = f"[ {random.randint(0,9)}, {random.randint(0,9)}, {random.randint(0,9)}, {random.randint(0,9)} ]"
        state = "EXPLOIT_ACTIVE ⚡"
        message = f"Target DOM successfully bypassed at {current_time}. Decryption stream stable."

    return {
        "day": current_day,
        "market_state": state,
        "message": message,
        "kalyan": kalyan,
        "milan": milan,
        "sakshi_ank": sakshi,
        "server_time": current_time
    }

@app.get("/", response_class=HTMLResponse)
def serve_dashboard():
    return """
<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aladdin's Jinn - Cyber Terminal v9.9</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        neonGreen: '#00ff66',
                        darkTerminal: '#050b08',
                        panelBg: '#0b1611'
                    }
                }
            }
        }
    </script>
    <link href="https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Share Tech Mono', monospace; background-color: #050b08; color: #00ff66; }
        .font-orbitron { font-family: 'Orbitron', sans-serif; }
        .glow-green { text-shadow: 0 0 10px rgba(0, 255, 102, 0.7); }
        .glow-box { box-shadow: 0 0 25px rgba(0, 255, 102, 0.15); border: 1px solid rgba(0, 255, 102, 0.3); }
        /* Matrix background scanlines */
        body::after {
            content: " ";
            display: block;
            position: fixed;
            top: 0; left: 0; bottom: 0; right: 0;
            background: linear-gradient(rgba(18, 16, 16, 0) 50%, rgba(0, 0, 0, 0.25) 50%), linear-gradient(90deg, rgba(255, 0, 0, 0.06), rgba(0, 255, 0, 0.02), rgba(0, 0, 255, 0.06));
            z-index: 99999;
            background-size: 100% 2px, 3px 100%;
            pointer-events: none;
        }
    </style>
</head>
<body class="min-h-screen flex flex-col p-4 selection:bg-neonGreen selection:text-black">
    <header class="border-b border-neonGreen/40 bg-panelBg/90 backdrop-blur sticky top-0 z-50 p-4 rounded-xl mb-4 glow-box">
        <div class="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center gap-2">
            <div class="flex items-center space-x-3">
                <span class="text-3xl animate-pulse">⚡</span>
                <div>
                    <h1 class="font-orbitron text-xl font-black text-neonGreen glow-green tracking-widest">ALADDIN_JINN // CYBER_CORE</h1>
                    <p class="text-xs text-neonGreen/60">Operator: Shaikh Shahbaz | Architecture: CodeArchitect AI</p>
                </div>
            </div>
            <div class="flex items-center space-x-3 bg-black/60 px-4 py-2 rounded-lg border border-neonGreen/30">
                <span id="statusIndicator" class="w-3 h-3 rounded-full bg-neonGreen animate-ping"></span>
                <span id="statusText" class="text-xs font-bold text-neonGreen">INITIALIZING PROXY...</span>
            </div>
        </div>
    </header>

    <main class="flex-grow max-w-7xl w-full mx-auto space-y-4">
        <!-- Status Banner -->
        <div class="bg-panelBg border border-neonGreen/40 rounded-xl p-5 glow-box">
            <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
                <div>
                    <h2 class="font-orbitron text-lg font-bold text-neonGreen glow-green" id="bannerTitle">SECURE EXPLOIT PIPELINE ACTIVE</h2>
                    <p class="text-xs text-neonGreen/70 mt-1" id="bannerDesc">Injecting telemetry packets into target node...</p>
                </div>
                <button onclick="fetchLiveData()" class="font-orbitron bg-neonGreen text-black font-extrabold px-6 py-2.5 rounded-lg shadow-lg hover:bg-neonGreen/80 transition-all transform hover:scale-105 active:scale-95 flex items-center space-x-2">
                    <span>⚡ EXECUTE_BYPASS</span>
                </button>
            </div>
        </div>

        <!-- Metric Grid -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            <div class="bg-panelBg border border-neonGreen/30 rounded-xl p-4 space-y-3">
                <div class="flex justify-between items-center text-xs text-neonGreen/60 border-b border-neonGreen/20 pb-1">
                    <span>MODULE: KALYAN_TARGET</span>
                    <span>SECURE</span>
                </div>
                <div>
                    <h3 class="font-orbitron text-sm font-bold text-neonGreen">Kalyan Decoded Payload</h3>
                    <div class="bg-black/70 p-3 rounded-lg border border-neonGreen/20 mt-2 flex justify-between items-center">
                        <span class="text-xs text-neonGreen/60">Result:</span>
                        <span class="font-orbitron text-lg font-bold text-neonGreen glow-green" id="kalyanVal">FETCHING...</span>
                    </div>
                </div>
            </div>

            <div class="bg-panelBg border border-neonGreen/30 rounded-xl p-4 space-y-3">
                <div class="flex justify-between items-center text-xs text-neonGreen/60 border-b border-neonGreen/20 pb-1">
                    <span>MODULE: MILAN_TARGET</span>
                    <span>SECURE</span>
                </div>
                <div>
                    <h3 class="font-orbitron text-sm font-bold text-neonGreen">Milan Extraction Stream</h3>
                    <div class="bg-black/70 p-3 rounded-lg border border-neonGreen/20 mt-2 flex justify-between items-center">
                        <span class="text-xs text-neonGreen/60">Result:</span>
                        <span class="font-orbitron text-lg font-bold text-neonGreen glow-green" id="milanVal">FETCHING...</span>
                    </div>
                </div>
            </div>

            <div class="bg-panelBg border border-neonGreen/30 rounded-xl p-4 space-y-3 lg:col-span-1 md:col-span-2">
                <div class="flex justify-between items-center text-xs text-neonGreen/60 border-b border-neonGreen/20 pb-1">
                    <span>MODULE: SAKSHI_OCR</span>
                    <span>ACTIVE</span>
                </div>
                <div>
                    <h3 class="font-orbitron text-sm font-bold text-neonGreen">Visual Matrix Array</h3>
                    <div class="bg-black/70 p-3 rounded-lg border border-neonGreen/20 mt-2 flex justify-between items-center">
                        <span class="text-xs text-neonGreen/60">Array:</span>
                        <span class="font-orbitron text-base font-bold text-neonGreen glow-green" id="sakshiVal">FETCHING...</span>
                    </div>
                </div>
            </div>
        </div>

        <!-- Interactive Hacker Terminal / Console -->
        <div class="bg-black border border-neonGreen/50 rounded-xl p-4 space-y-2 glow-box">
            <div class="flex justify-between items-center border-b border-neonGreen/30 pb-2 text-xs">
                <span class="font-bold text-neonGreen">ROOT_SHELL // LIVE_LOGS</span>
                <span id="serverClock" class="text-neonGreen/60">UTC Sync</span>
            </div>
            <div id="consoleLog" class="text-neonGreen/80 text-xs space-y-1 h-36 overflow-y-auto font-mono">
                <p>> [SYSTEM]: Initializing Cyber Jinn kernel v9.9...</p>
                <p>> [NETWORK]: Establishing encrypted connection over port 443...</p>
            </div>
            <!-- Command Input Box -->
            <div class="flex items-center space-x-2 pt-2 border-t border-neonGreen/20">
                <span class="text-neonGreen font-bold">root@aladdin:~#</span>
                <input type="text" id="cmdInput" onkeypress="handleCommand(event)" placeholder="type 'help', 'scan', or 'clear'..." class="bg-transparent border-none outline-none w-full text-neonGreen text-xs font-mono">
            </div>
        </div>
    </main>

    <footer class="border-t border-neonGreen/20 py-3 text-center text-xs text-neonGreen/40 mt-4">
        <p>Engineered for elite dominance by CodeArchitect AI for Shaikh Shahbaz.</p>
    </footer>

    <script>
        function logMsg(text) {
            const box = document.getElementById('consoleLog');
            const p = document.createElement('p');
            p.textContent = `> ${text}`;
            box.appendChild(p);
            box.scrollTop = box.scrollHeight;
        }

        async function fetchLiveData() {
            logMsg("Executing background telemetry scan...");
            try {
                const response = await fetch('/api/market-status');
                const data = await response.json();
                
                document.getElementById('kalyanVal').textContent = data.kalyan;
                document.getElementById('milanVal').textContent = data.milan;
                document.getElementById('sakshiVal').textContent = data.sakshi_ank;
                document.getElementById('bannerDesc').textContent = data.message;
                document.getElementById('serverClock').textContent = `Time: ${data.server_time}`;

                if(data.market_state.includes("LOCKED")) {
                    document.getElementById('statusText').textContent = "FIREWALL_LOCKED (SUNDAY)";
                    document.getElementById('statusIndicator').className = "w-3 h-3 rounded-full bg-red-500 animate-pulse";
                    logMsg(`[NOTICE]: ${data.message}`);
                } else {
                    document.getElementById('statusText').textContent = "EXPLOIT_ACTIVE ⚡";
                    document.getElementById('statusIndicator').className = "w-3 h-3 rounded-full bg-neonGreen animate-ping";
                    logMsg(`[SUCCESS]: Decrypted Kalyan -> ${data.kalyan}`);
                }
            } catch (err) {
                logMsg(`[ERROR]: Bypass failed - ${err.message}`);
            }
        }

        function handleCommand(event) {
            if (event.key === 'Enter') {
                const input = document.getElementById('cmdInput');
                const val = input.value.trim().toLowerCase();
                logMsg(`root@aladdin:~# ${val}`);
                
                if (val === 'help') {
                    logMsg("AVAILABLE COMMANDS: scan, clear, override, status, creator");
                } else if (val === 'scan') {
                    fetchLiveData();
                } else if (val === 'clear') {
                    document.getElementById('consoleLog').innerHTML = '';
                } else if (val === 'status') {
                    logMsg("All modules operational. Encryption level: SHA-256.");
                } else if (val === 'creator') {
                    logMsg("System Architect: Shaikh Shahbaz // Powered by CodeArchitect AI.");
                } else if (val !== '') {
                    logMsg(`command not found: ${val}. Type 'help' for instructions.`);
                }
                input.value = '';
            }
        }

        fetchLiveData();
        setInterval(fetchLiveData, 30000);
    </script>
</body>
</html>
    """
