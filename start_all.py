import subprocess
import webbrowser
import sys
import time
import os
import socket

# ---------- CONFIG ----------
BACKEND_FILE = "grill_server.py"
FRONTEND_PORT = 8000
HTML_FILE = "khumariyaan_grill_full.html"

# ---------- FILE CHECK ----------
if not os.path.exists(BACKEND_FILE):
    print(f"Error: {BACKEND_FILE} not found!")
    sys.exit(1)
if not os.path.exists(HTML_FILE):
    print(f"Error: {HTML_FILE} not found!")
    sys.exit(1)

# ---------- DETECT LAN IP ----------
def get_lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # doesn't have to be reachable
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip

LAN_IP = get_lan_ip()
print(f"Detected LAN IP: {LAN_IP}")

# ---------- START BACKEND ----------
print("\nStarting Flask backend...")
backend_proc = subprocess.Popen([sys.executable, BACKEND_FILE])
time.sleep(2)  # give it time to start

# ---------- START FRONTEND ----------
print(f"\nStarting frontend HTTP server on port {FRONTEND_PORT} (IPv4)...")
frontend_proc = subprocess.Popen([
    sys.executable, "-m", "http.server", str(FRONTEND_PORT), "--bind", "0.0.0.0"
])
time.sleep(2)

# ---------- OPEN BROWSER ----------
laptop_url = f"http://127.0.0.1:{FRONTEND_PORT}/{HTML_FILE}"
lan_url = f"http://{LAN_IP}:{FRONTEND_PORT}/{HTML_FILE}"
print("\nFrontend URLs:")
print(f" - Laptop: {laptop_url}")
print(f" - Phone/Tablet (same Wi-Fi): {lan_url}")

print("\nOpening frontend in your default browser...")
webbrowser.open(laptop_url)

print("\nServers are running. Press Ctrl+C to stop both.")

try:
    backend_proc.wait()
    frontend_proc.wait()
except KeyboardInterrupt:
    print("\nStopping servers...")
    backend_proc.terminate()
    frontend_proc.terminate()
