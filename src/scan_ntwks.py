# Tool 2: Scan Nearby WiFi Networks
from re import search

from config import _run
from core import IS_LNX, IS_MAC, IS_WIN, RS, C, G, R, W, Y


def scan_networks():
  """WiFi Netwwork Scanner Function"""
  print(f"\n{G}[+] Scanning for nearby WiFi networks...{RS}")

  # Scan using different commands based on OS
  if IS_WIN:
    print(f"{C}[*]{W} Using Windows netsh...{RS}")
    result = _run("netsh wlan show networks mode=bssid")

  elif IS_LNX:
    print(f"{C}[*]{W} Using Linux iwlist...{RS}")
    result = _run("iwlist scanning")

  elif IS_MAC:
    print(f"{C}[*]{W} Using MacOS airport...{RS}")
    result = _run(
      "/System/Library/PrivateFrameworks/Apple80211.framework/Versions/Current/Resources/airport -s"
    )

  else:
    print(f"{R}[!] Unsupported OS for WiFi scanning.{RS}")
    return

  # Parse and display results
  networks = []
  for line in result.splitlines():
    line = line.strip()
    if not line:
      continue

    # Extract SSID and signal strength
    if "SSID" in line or "ESSID" in line:
      parts = line.split()
      for i, part in enumerate(parts):
        if (part.upper() in ["SSID", "ESSID"]) and (i + 1 < len(parts)):
          ssid = parts[i + 1].strip(":")
          networks.append(ssid)

    if "Signal level" in line or "signal:" in line:
      match = search(r"(-?\d+)\s*dBm", line)
      if match:
        signal = match.group(1)
        print(f"  {G}[+]{RS} SSID: {C}{ssid}{RS} | SIGNAL: {Y}{signal} dBm{RS}")

  if not networks:
    print(f"{R}[!] No WiFi network found.{RS}")
