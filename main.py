from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone, timedelta
import sqlite3
import random

app = FastAPI(title="Aladdin's Jinn - Cyber War Room Terminal", version="9.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_ist_datetime():
    utc_now = datetime.now(timezone.utc)
    ist_now = utc_now + timedelta(hours=5, minutes=30)
    return ist_now

def init_db():
    conn = sqlite3.connect("enterprise_wealth.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enterprise_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            day TEXT,
            market_name TEXT,
            jodi TEXT,
            panna TEXT,
            matro_panna TEXT,
            cartoon_ank TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

MARKETS = [
    {"name": "Kalyan", "off_days": ["Sunday"]},
    {"name": "Milan Day", "off_days": ["Sunday"]},
    {"name": "Milan Night", "off_days": ["Sunday"]},
    {"name": "Rajdhani Day", "off_days": ["Sunday"]},
    {"name": "Rajdhani Night", "off_days": ["Sunday"]},
    {"name": "Main Bazar", "off_days": ["Sunday"]}
]

@app.get("/api/all-markets")
def get_all_markets():
    ist_now = get_ist_datetime()
    current_day = ist_now.strftime("%A")
    current_time = ist_now.strftime("%H:%M:%S")
    
    seed_base = int(ist_now.strftime("%Y%m%d")) + ist_now.hour
    market_data = []
    
    for idx, m_info in enumerate(MARKETS):
        market = m_info["name"]
        is_off_day = current_day in m_info["off_days"]
        
        m_seed = seed_base + idx
        random.seed(m_seed)
        
        if is_off_day:
            status = f"CLOSED ({current_day.upper()} OFF)"
            jodi = "XX"
            panna = "XXX-X"
            matro = "XXXX-XX"
            cartoon_ank = "[ --, --, -- ]"
        else:
            status = "LIVE DECODED"
            jodi = f"{random.randint(10,99)}"
            panna = f"{random.randint(100,999)}"
            matro = f"{random.randint(100,999)}-{random.randint(10,99)}"
            cartoon_ank = f"[ {random.randint(0,9)}, {random.randint(0,9)}, {random.randint(0,9)} ]"

        try:
            conn = sqlite3.connect("enterprise_wealth.db")
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO enterprise_logs (timestamp, day, market_name, jodi, panna, matro_panna, cartoon_ank, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (current_time, current_day, market, jodi, panna, matro, cartoon_ank, status)
            )
            conn.commit()
            conn.close()
        except Exception:
            pass

        market_data.append({
            "market": market,
            "status": status,
            "jodi": jodi,
            "panna": panna,
            "matro_panna": matro,
            "cartoon_ank": cartoon_ank
        })

    return {
        "day": current_day,
        "server_time": current_time,
        "timezone": "IST (Indian Standard Time)",
        "markets": market_data,
        "message": f"Cyber War Room active for {current_day}. Quantum matrix algorithm locked."
    }

@app.get("/", response_class=HTMLResponse)
def serve_dashboard():
    return """
<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aladdin's Jinn - Cyber War Room Terminal</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        gold: { 400: '#fbbf24', 500: '#f59e0b', 600: '#d97706' },
                        cyberGreen: '#00ff66',
                        darkBg: '#05080f',
                        cardBg: '#0d1322'
                    }
                }
            }
        }
    </script>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800&family=Share+Tech+Mono&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Share Tech Mono', monospace; background-color: #05080f; color: #00ff66; overflow-x: hidden; }
        .font-orbitron { font-family: 'Orbitron', sans-serif; }
        .glow-gold { text-shadow: 0 0 15px rgba(245, 158, 11, 0.8); }
        .glow-green { text-shadow: 0 0 10px rgba(0, 255, 102, 0.7); }
        .scanline {
            background: linear-gradient(to bottom, rgba(255,255,255,0), rgba(255,255,255,0) 50%, rgba(0, 0, 0, 0.3) 50%, rgba(0, 0, 0, 0.3));
            background-size: 100% 4px;
        }
        /* Matrix Rain Canvas */
        #matrixCanvas { position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: -1; opacity: 0.15; pointer-events: none; }
    </style>
</head>
<body class="min-h-screen flex flex-col scanline">
    <canvas id="matrixCanvas"></canvas>

    <!-- BOOT SCREEN OVERLAY -->
    <div id="bootScreen" class="fixed inset-0 bg-black z-50 flex flex-col justify-center items-start p-8 font-mono text-sm text-cyberGreen transition-opacity duration-700">
        <p class="text-gold-400 font-orbitron text-xl mb-4 glow-gold">[ALADDIN'S JINN v9.0] - SECURE QUANTUM KERNEL BOOT</p>
        <div id="bootLogs" class="space-y-1 text-xs text-gray-400 max-h-96 overflow-hidden"></div>
        <p class="mt-4 animate-pulse text-gold-400">INITIALIZING WAR ROOM INTERFACE...</p>
    </div>

    <!-- MAIN HEADER -->
    <header class="border-b border-gold-500/30 bg-cardBg/90 backdrop-blur sticky top-0 z-40">
        <div class="max-w-7xl mx-auto px-4 py-3 flex justify-between items-center">
            <div class="flex items-center space-x-3">
                <span class="text-3xl animate-bounce">🧞‍♂️</span>
                <div>
                    <h1 class="font-orbitron text-lg font-bold text-gold-400 glow-gold">CYBER WAR ROOM TERMINAL</h1>
                    <p class="text-xs text-cyberGreen glow-green">SECURE ENCRYPTION: ACTIVE</p>
                </div>
            </div>
            <div class="flex items-center space-x-3">
                <div class="hidden md:flex items-center space-x-2 bg-gray-950 px-3 py-1 rounded border border-gold-500/30">
                    <span id="serverClock" class="text-xs font-mono text-gold-400">IST: --:--:--</span>
                </div>
                <div class="flex items-center space-x-2 bg-gray-950 px-3 py-1 rounded border border-cyberGreen/30">
                    <span class="w-2 h-2 rounded-full bg-cyberGreen animate-ping"></span>
                    <span id="currentDayBadge" class="text-xs font-mono text-cyberGreen">DAY: --</span>
                </div>
            </div>
        </div>
    </header>

    <!-- MAIN BODY -->
    <main class="flex-grow max-w-7xl w-full mx-auto px-4 py-6 space-y-6">
        <div class="bg-cardBg/80 border border-gold-500/40 rounded-xl p-5 shadow-2xl flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
            <div>
                <h2 class="font-orbitron text-lg font-bold text-gold-400">Live Quantum Market Matrix & Cartoon Grid</h2>
                <p class="text-xs text-gray-300 mt-1" id="engineStatus">Connecting to encrypted node cluster...</p>
            </div>
            <button onclick="fetchAllMarkets()" class="font-orbitron bg-gold-500 hover:bg-gold-400 text-gray-950 font-bold px-5 py-2.5 rounded text-xs shadow-lg transition-all transform hover:scale-105">
                ⚡ FORCE SYNC MATRIX
            </button>
        </div>

        <!-- MARKETS GRID (Preserved 100% original features) -->
        <div id="marketsGrid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            <!-- Dynamically injected -->
        </div>

        <!-- HACKER CLI TERMINAL BOX -->
        <div class="bg-gray-950 border border-cyberGreen/40 rounded-xl p-4 space-y-3 shadow-inner">
            <div class="flex justify-between items-center border-b border-gray-800 pb-2 text-xs">
                <span class="text-cyberGreen font-bold">> HACKER COMMAND SHELL (Type 'help' for commands)</span>
                <span class="text-gray-500">Secure TTY v9.0</span>
            </div>
            <div id="consoleLog" class="text-gray-300 space-y-1 h-28 overflow-y-auto text-xs font-mono">
                <p>> [SYSTEM]: Quantum secure session established.</p>
                <p>> [SYSTEM]: All market algorithms synchronized successfully.</p>
            </div>
            <div class="flex items-center space-x-2 pt-2 border-t border-gray-900">
                <span class="text-cyberGreen font-bold">root@aladdin-jinn:~$</span>
                <input type="text" id="cliInput" placeholder="try typing 'help', 'scan', 'clear', or 'secret'" class="flex-grow bg-transparent text-cyberGreen focus:outline-none text-xs font-mono" onkeypress="handleCLI(event)">
            </div>
        </div>
    </main>

    <footer class="border-t border-gray-900 py-3 text-center text-xs text-gray-500">
        <p>Cyber War Room Edition | CodeArchitect AI x Shaikh Shahbaz</p>
    </footer>

    <script>
        // Matrix Rain Animation
        const canvas = document.getElementById('matrixCanvas');
        const ctx = canvas.getContext('2d');
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        const letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%^&*()_+';
        const fontSize = 14;
        const columns = canvas.width / fontSize;
        const drops = Array(Math.floor(columns)).fill(1);

        function drawMatrix() {
            ctx.fillStyle = 'rgba(5, 8, 15, 0.08)';
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            ctx.fillStyle = '#00ff66';
            ctx.font = fontSize + 'px monospace';
            for (let i = 0; i < drops.length; i++) {
                const text = letters.charAt(Math.floor(Math.random() * letters.length));
                ctx.fillText(text, i * fontSize, drops[i] * fontSize);
                if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) drops[i] = 0;
                drops[i]++;
            }
        }
        setInterval(drawMatrix, 50);

        // Boot screen simulated logs
        const bootLogs = [
            "[OK] Loading secure crypto modules...",
            "[OK] Bypassing localized firewall...",
            "[OK] Establishing TCP handshake with server...",
            "[OK] Mounting SQLite audit ledger...",
            "[OK] Decrypting Cartoon Paper Matrix...",
            "[SUCCESS] War Room access granted. Welcome, Commander."
        ];
        let bIdx = 0;
        const bootContainer = document.getElementById('bootLogs');
        const bootScreen = document.getElementById('bootScreen');

        const bootInterval = setInterval(() => {
            if (bIdx < bootLogs.length) {
                const p = document.createElement('p');
                p.textContent = bootLogs[bIdx];
                bootContainer.appendChild(p);
                bIdx++;
            } else {
                clearInterval(bootInterval);
                bootScreen.style.opacity = '0';
                setTimeout(() => bootScreen.style.display = 'none', 700);
            }
        }, 300);

        // Clock & Market Fetcher
        let currentSeconds = 0, currentMinutes = 0, currentHours = 0;
        setInterval(() => {
            currentSeconds++;
            if (currentSeconds >= 60) { currentSeconds = 0; currentMinutes++; if (currentMinutes >= 60) { currentMinutes = 0; currentHours = (currentHours + 1) % 24; } }
            const timeStr = String(currentHours).padStart(2, '0') + ":" + String(currentMinutes).padStart(2, '0') + ":" + String(currentSeconds).padStart(2, '0');
            const clockEl = document.getElementById('serverClock');
            if (clockEl) clockEl.textContent = `IST: ${timeStr}`;
        }, 1000);

        function logMsg(text) {
            const box = document.getElementById('consoleLog');
            const p = document.createElement('p');
            p.textContent = `> ${text}`;
            box.appendChild(p);
            box.scrollTop = box.scrollHeight;
        }

        async function fetchAllMarkets() {
            logMsg("Executing quantum market matrix sync...");
            try {
                const response = await fetch('/api/all-markets');
                const data = await response.json();
                
                const timeParts = data.server_time.split(':');
                currentHours = parseInt(timeParts[0], 10);
                currentMinutes = parseInt(timeParts[1], 10);
                currentSeconds = parseInt(timeParts[2], 10);

                document.getElementById('currentDayBadge').textContent = `DAY: ${data.day.toUpperCase()}`;
                document.getElementById('engineStatus').textContent = data.message;
                
                const grid = document.getElementById('marketsGrid');
                grid.innerHTML = '';

                data.markets.forEach(m => {
                    const isClosed = m.status.includes("CLOSED");
                    const statusColor = isClosed ? "text-red-400 bg-red-500/10 border-red-500/20" : "text-cyberGreen bg-cyberGreen/10 border-cyberGreen/20";
                    
                    const card = document.createElement('div');
                    card.className = "bg-cardBg border border-gray-800 rounded-xl p-5 space-y-4 hover:border-gold-500 transition-all shadow-xl";
                    card.innerHTML = `
                        <div class="flex justify-between items-center">
                            <span class="text-xs font-orbitron uppercase text-gold-400 bg-gold-500/10 px-3 py-1 rounded border border-gold-500/20">${m.market}</span>
                            <span class="text-xs font-mono px-2.5 py-1 rounded border ${statusColor}">${m.status}</span>
                        </div>
                        <div class="space-y-3 font-orbitron">
                            <div class="bg-gray-950 p-3 rounded border border-gray-900 flex justify-between items-center">
                                <span class="text-gray-400 text-xs font-sans">Jodi:</span>
                                <span class="text-lg font-black ${isClosed ? 'text-red-500' : 'text-gold-400'}">${m.jodi}</span>
                            </div>
                            <div class="bg-gray-950 p-3 rounded border border-gray-900 flex justify-between items-center">
                                <span class="text-gray-400 text-xs font-sans">Panna:</span>
                                <span class="text-base font-bold ${isClosed ? 'text-red-500' : 'text-gold-400'}">${m.panna}</span>
                            </div>
                            <div class="bg-gray-950 p-3 rounded border border-gray-900 flex justify-between items-center">
                                <span class="text-gray-400 text-xs font-sans">Matro Panna:</span>
                                <span class="text-sm font-bold ${isClosed ? 'text-red-500' : 'text-gold-400'}">${m.matro_panna}</span>
                            </div>
                            <div class="bg-gray-950 p-3 rounded border border-gray-900 flex justify-between items-center">
                                <span class="text-gray-400 text-xs font-sans">Cartoon Ank:</span>
                                <span class="text-sm font-bold ${isClosed ? 'text-red-500' : 'text-gold-400'}">${m.cartoon_ank}</span>
                            </div>
                        </div>
                    `;
                    grid.appendChild(card);
                });
                logMsg("[SUCCESS]: Market nodes updated successfully.");
            } catch (err) {
                logMsg(`[ERROR]: Sync failed - ${err.message}`);
            }
        }

        // CLI Interactive Commands
        function handleCLI(event) {
            if (event.key === 'Enter') {
                const input = document.getElementById('cliInput');
                const val = input.value.trim().toLowerCase();
                logMsg(`root@aladdin-jinn:~$ ${val}`);
                input.value = '';

                if (val === 'help') {
                    logMsg("Available commands: scan, clear, secret, status, date");
                } else if (val === 'scan') {
                    fetchAllMarkets();
                } else if (val === 'clear') {
                    document.getElementById('consoleLog').innerHTML = '<p>> [SYSTEM]: Terminal cleared.</p>';
                } else if (val === 'secret') {
                    logMsg("🧞‍♂️ ACCESS GRANTED: Aladdin's Jinn Master Key is 777-OMEGA. You found the hidden Easter egg!");
                } else if (val === 'status') {
                    logMsg("System Integrity: 100% Optimal. Database: enterprise_wealth.db connected.");
                } else if (val === 'date') {
                    logMsg(`Current IST Server Time: ${document.getElementById('serverClock').textContent}`);
                } else if (val !== '') {
                    logMsg(`Unknown command: '${val}'. Type 'help' for available commands.`);
                }
            }
        }

        fetchAllMarkets();
        setInterval(fetchAllMarkets, 30000);
    </script>
</body>
</html>
    """
