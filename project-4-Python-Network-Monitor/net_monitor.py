import socket
import subprocess
import platform
from datetime import datetime

TARGETS = [
    ("Google DNS", "8.8.8.8", 53),
    ("Cloudflare DNS", "1.1.1.1", 53),
    ("Example Web Server", "example.com", 80),
    ("GitHub HTTPS", "github.com", 443),
]

def check_ping(host):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    result = subprocess.run(["ping", param, "1", host], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return "UP" if result.returncode == 0 else "DOWN"

def check_port(host, port):
    try:
        with socket.create_connection((host, port), timeout=2):
            return "OPEN"
    except OSError:
        return "CLOSED"

print(f"--- Network Health & Port Audit [{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ---")
for name, host, port in TARGETS:
    icmp_status = check_ping(host)
    port_status = check_port(host, port)
    print(f"{name:<20} ({host:<11}) | ICMP: {icmp_status:<4} | Port {port}: {port_status}")
