import subprocess

from core import RS, SCAN_TIMEOUT, C, R, W, Y, inputNum


# Helper Functions
def _run(cmd: str, shell: bool = True, timeout: int = SCAN_TIMEOUT):
  """Run system commands safely and return (returncode, stdout, stderr)"""
  try:
    return subprocess.check_output(
      cmd, shell=shell, stderr=subprocess.STDOUT, timeout=timeout
    ).decode("utf-8", errors="ignore")
  except subprocess.TimeoutExpired:
    return (-1, "", "TIMEOUT")
  except Exception as e:
    return (-1, "", str(e))


def menu():
  """Wireless Reconnaissance, Attack Techniques & Security Assessment"""
  from deauth_attack import deauth_attack
  from dict_attack import dictionary_attack
  from handshake_capture import handshake_capture
  from rcvr_wifi_pwds import recover_wifi_passwords
  from scan_ntwks import scan_networks
  from wifi_jamming import beacon_flood

  while True:
    print(f"{C}╔{'═' * 58}╗{RS}")
    print(f"{C}||{W} WiFi Hacking & Password Recovery              {C}||{RS}")
    print(f"{C}||{W} [01] {R} Recover Saved WiFi Passwords (All OS)     {C}||{RS}")
    print(f"{C}||{W} [02] {R} Scan Nearby WiFi Networks                 {C}||{RS}")
    print(f"{C}||{W} [03] {R} WiFi Deauthentication Attack              {C}||{RS}")
    print(f"{C}||{W} [04] {R} WPA/WPA2 Handshake Capture                {C}||{RS}")
    print(f"{C}||{W} [05] {R} WPA/WPA2 Dictionary Attack                {C}||{RS}")
    print(f"{C}||{W} [06] {R} WiFi Jamming (Beacon Flood)               {C}||{RS}")
    print(f"{C}||{W} [0]  {R} Back to Main Menu                       {C}||{RS}")
    print(f"{C}╚{'═' * 58}╝{RS}")

    ch = inputNum(f"\n{Y} DeadRoot[WiFi] » {RS}", default=0, min=0, max=6)
    match ch:
      case 0:
        break
      case 1:
        recover_wifi_passwords()
      case 2:
        scan_networks()
      case 3:
        deauth_attack()
      case 4:
        handshake_capture()
      case 5:
        dictionary_attack()
      case 6:
        beacon_flood()
      case _:
        print(f"{R}[!] INVALID OPTION{RS}")
