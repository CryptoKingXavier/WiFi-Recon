# Tool 1: Recover Saved WiFi Passwords
from os import listdir, name, system
from os.path import exists, join
from re import findall, finditer, search

from config import _run
from core import IS_LNX, IS_MAC, IS_WIN, RS, C, G, R, Y


def recover_wifi_passwords():
  """Recover WiFi Passwords Function"""
  print(f"\n{G}[+] Scanning for saved WiFi credentials...{RS}")
  saved = []

  # Windows Section
  if IS_WIN:
    out = _run('netsh wlan show profiles')
    profiles = findall(r'All User Profile\s+:\s+(.+)', out)
    for i, p in enumerate(profiles, 1):
      try:
        p = p.strip()
        detail = _run(f'netsh wlan show profile "{p}" key=clear')
        match = search(r"Key Content\s+:\s+(.+)", detail)
        pwd = match.group(1).strip() if match else "[NO PASSWORD / OPEN]"
        saved.append((p, pwd))
        print(f"  {G}{i:02d}{RS} SSID: {C}{p}{RS} | PASSWORD: {Y}{pwd}{RS}")
      except:
        pass

  # Linux Section
  elif IS_LNX:
    nm_path = "/etc/NetworkManager/system-connections/"
    if exists(nm_path):
      for f in listdir(nm_path):
        try:
          with open(join(nm_path, f), "r") as fp:
            data = fp.read()
          ssid = f
          psk = search(r'psk=(.+)', data)
          pwd = psk.group(1).strip() if psk else "[OPEN]"
          saved.append((ssid, pwd))
          print(f"  {G}[+]{RS} SSID: {C}{ssid}{RS} | PASSWORD: {Y}{pwd}{RS}")
        except:
          pass

    wpa_path = "/etc/wpa_supplicant/"
    if exists(wpa_path):
      for f in listdir(wpa_path):
        try:
          with open(join(wpa_path, f), "r") as fp:
            data = fp.read()
          for m in finditer(r'ssid="(.+)"\s+psk="(.+)"', data):
            saved.append((m.group(1), m.group(2)))
            print(
              f"  {G}[+]{RS} SSID: {C}{m.group(1)}{RS} | PASSWORD: {Y}{m.group(2)}{RS}"
            )
        except:
          pass

  # MacOS Section
  elif IS_MAC:
    out = _run('security find-generic-password -wa "WiFi"')
    if out:
      lines = out.strip().splitlines()
      for line in lines:
        if ":" in line:
          ssid, pwd = line.split(":", 1)
          print(
            f"  {G}[+]{RS} SSID: {C}{ssid.strip()}{RS} | PASSWORD: {Y}{pwd.strip()}{RS}"
          )

  if not saved:
    print(f"{R}[!] No saved WiFi passwords found.{RS}")
  else:
    print(f"{G}[+] Total {len(saved)} WiFi profiles found.{RS}")


if __name__ == "__main__":
  system("cls" if name == "nt" else "clear")
  recover_wifi_passwords()