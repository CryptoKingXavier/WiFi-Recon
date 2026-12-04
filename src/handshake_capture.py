# Tool 4: WPA/WPA2 Handshake Capture
from os.path import exists
from subprocess import PIPE, Popen
from time import sleep

from pyinputplus import inputStr

from core import IS_LNX, IS_MAC, RS, C, G, R, W, Y


def handshake_capture():
  """WPA/WPA2 Handshake Capture"""
  print(f"\n{G}[+] Starting handshake capture...{RS}")
  
  # Select interface
  if IS_LNX:
    iface = inputStr(f"{Y} Interface (e.g. wlan0): {RS}", default="wlan0")
  
  elif IS_MAC:
    iface = inputStr(f"{Y} Interface (e.g. en0): {RS}", default="en0")
  
  else:
    iface = inputStr(f"{Y} Interface (e.g. Wi-Fi): {RS}")
  
  # Target network
  target = inputStr(f"{Y} Target BSSID (AP MAC): {RS}")
  if not target:
    print(f"{R}[!] Target BSSID is required.{RS}")
    return

  # Build command
  cmd = ["airdump-ng", "-c", "all", "--bssid", target, "-w", "handshake", iface]
  print(f"{G}[+] Running: {' '.join(cmd)}{RS}")
  
  try:
    proc = Popen(cmd, stdout=PIPE, stderr=PIPE)
    sleep(60)
    proc.terminate()
    proc.wait()
  except KeyboardInterrupt:
    print(f"{Y}\n[!] Capture stopped by user.{RS}")
  
  # Check for handshake file
  cap_file = "handshake-01.cap"
  if exists(cap_file):
    print(f"{G}[+] Handshake captured successfully!{RS}")
    print(f"{C} File saved as: {W}{cap_file}{RS}")
  else:
    print(f"{R}[!] No handshake file found.{RS}")
  