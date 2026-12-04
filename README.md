# Wireless Reconnaissance, Attack Techniques & Security Assessment (`DeadRoot[WiFi]`)

> **Version:** `1.0.0` | **Python:** `3.10+` (uses structural pattern matching `match`/`case`) | **Platforms:** Windows, Linux, macOS

A modular Python CLI toolkit for wireless network auditing, credential recovery, reconnaissance, active IEEE 802.11 assessment workflows, and auxiliary OCR extraction.

---

## ⚠️ Legal & Ethical Disclaimer

**FOR AUTHORIZED SECURITY TESTING, EDUCATIONAL RESEARCH, AND DEFENSIVE AUDITING ONLY.**

The techniques implemented and wrapped by this repository—including credential extraction, deauthentication frame injection, WPA/WPA2 4-way handshake capture, offline dictionary cracking, and wireless denial-of-service—can disrupt networks and access sensitive credentials.

- **Explicit Authorization Required:** Only execute these modules against wireless networks, access points, and hosts you own or have explicit, written permission to test.
- **Regulatory Compliance:** Unauthorized interception of wireless traffic, disruption of RF communications, or unauthorized network access violates laws in most jurisdictions (e.g., the Computer Fraud and Abuse Act in the US, the Computer Misuse Act in the UK, and equivalent telecommunications/cybercrime statutes worldwide).
- **No Warranty:** The authors and contributors assume no liability for misuse, service disruption, or damages resulting from the use of this software.

---

## Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Architecture & Project Structure](#architecture--project-structure)
- [Platform Support Matrix](#platform-support-matrix)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Module Reference](#module-reference)
  - [Core & Configuration (`src/core/`, `src/config.py`)](#core--configuration-srccore-srcconfigpy)
  - [01 — Saved Wi-Fi Password Recovery (`src/rcvr_wifi_pwds.py`)](#01--saved-wi-fi-password-recovery-srcrcvr_wifi_pwdspy)
  - [02 — Nearby Wi-Fi Network Scanner (`src/scan_ntwks.py`)](#02--nearby-wi-fi-network-scanner-srcscan_ntwkspy)
  - [03 — Wi-Fi Deauthentication Attack (`src/deauth_attack.py`)](#03--wi-fi-deauthentication-attack-srcdeauth_attackpy)
  - [04 — WPA/WPA2 Handshake Capture (`src/handshake_capture.py`)](#04--wpawpa2-handshake-capture-srchandshake_capturepy)
  - [05 — WPA/WPA2 Dictionary Attack (`src/dict_attack.py`)](#05--wpawpa2-dictionary-attack-srcdict_attackpy)
  - [06 — Wi-Fi Jamming / Broadcast Deauth (`src/wifi_jamming.py`)](#06--wi-fi-jamming--broadcast-deauth-srcwifi_jammingpy)
  - [Auxiliary OCR Utility (`ocr/tesseract-ocr.py`)](#auxiliary-ocr-utility-ocrtesseract-ocrpy)
- [Configuration & Code Style](#configuration--code-style)
- [Security Considerations & Defensive Guidance](#security-considerations--defensive-guidance)
- [Known Issues & Technical Debt](#known-issues--technical-debt)
- [Contributing](#contributing)

---

## Overview

This repository organizes common wireless security assessment tasks into an interactive menu-driven Python package (`src/`) backed by native OS networking utilities and the `aircrack-ng` suite, alongside a standalone Optical Character Recognition (OCR) helper (`ocr/`) for extracting text from image captures.

### Capabilities

1. **Local Credential Auditing:** Enumerates stored wireless profiles and plaintext PSKs from Windows `netsh`, Linux NetworkManager / `wpa_supplicant` configurations, and macOS Keychain.
2. **Passive Wireless Reconnaissance:** Discovers nearby SSIDs/ESSIDs and RSSI signal levels (`dBm`) using OS-native wireless utilities.
3. **802.11 Deauthentication Testing:** Sends targeted deauthentication frames to test client disconnection resilience and force WPA/WPA2 re-authentication.
4. **WPA/WPA2 Handshake Acquisition:** Captures EAPOL 4-way handshake frames to `.cap` packet capture files.
5. **Offline PSK Auditing:** Performs wordlist-based dictionary attacks against captured WPA/WPA2 handshakes.
6. **Wireless Availability / Disruption Testing:** Conducts continuous broadcast deauthentication or interface disruption checks.
7. **Image-to-Text Extraction (OCR):** Extracts text from stored image artifacts via Tesseract OCR.

---

## Tech Stack

### Core Language & Runtime
| Component | Details | Source |
| :--- | :--- | :--- |
| **Language** | Python `3.10+` (`match`/`case` syntax used in `src/config.py`) | [src/config.py](src/config.py) |
| **Python Standard Library** | `platform`, `subprocess`, `re`, `os`, `time` | `src/` |

### Python Dependencies (`requirements.txt`)
| Package | Purpose in Codebase | Status |
| :--- | :--- | :--- |
| `colorama` | Cross-platform ANSI terminal color initialization and foreground/style constants (`Fore`, `Style`) with graceful fallback | Used in [src/core/__init__.py](src/core/__init__.py) |
| `pyinputplus` | Validated interactive CLI prompts (`inputStr`, `inputInt`, `inputFilepath`, `inputNum`) | Used across `src/` |
| `pytesseract` | Python wrapper for the Tesseract OCR binary | Used in [ocr/tesseract-ocr.py](ocr/tesseract-ocr.py) |
| `pillow` | Image loading (`PIL.Image`) for OCR preprocessing | Used in [ocr/tesseract-ocr.py](ocr/tesseract-ocr.py) |
| `snoop` | Debugging/execution tracing utility | Declared in [requirements.txt](requirements.txt) |
| `python-dotenv` | `.env` environment variable loader | Declared in [requirements.txt](requirements.txt) |

### External System & Security Binaries
| Tool / Binary | Operating System | Used By |
| :--- | :--- | :--- |
| `netsh` | Windows | `rcvr_wifi_pwds.py`, `scan_ntwks.py` |
| `iwlist` (`wireless-tools`) | Linux | `scan_ntwks.py` |
| `nmcli` (NetworkManager) | Linux / Other | `wifi_jamming.py` |
| `airport` (Apple80211 PrivateFramework) | macOS | `scan_ntwks.py`, `wifi_jamming.py` |
| `security` (macOS Keychain CLI) | macOS | `rcvr_wifi_pwds.py` |
| `aircrack-ng` suite (`aircrack-ng`, `aireplay-ng`, `airodump-ng`) | Linux / macOS | `deauth_attack.py`, `handshake_capture.py`, `dict_attack.py`, `wifi_jamming.py` |
| **Tesseract OCR** (`tesseract.exe`) | Windows (configured path) | `ocr/tesseract-ocr.py` |

### Developer Tooling
| Tool | Configuration | Details |
| :--- | :--- | :--- |
| **Ruff** | [ruff.toml](ruff.toml) | Space indentation with `indent-width = 2` |
| **Git** | [.gitignore](.gitignore) | Ignores `.venv/`, `__pycache__/`, `cache/`, `.vscode/`, `images/`, build artifacts |

---

## Architecture & Project Structure

```text
wifi-ntwk-hack/
├── .gitignore                 # Excludes venv, cache, IDE configs, and local images/
├── README.md                  # Project documentation
├── requirements.txt           # Python package dependencies
├── ruff.toml                  # Ruff formatter configuration (2-space indent)
├── io/                        # Input/output workspace directory
├── images/                    # Local image assets for OCR (gitignored)
├── ocr/
│   └── tesseract-ocr.py       # Standalone Tesseract OCR image-to-text script
└── src/
    ├── core/
    │   └── __init__.py        # OS flags, ANSI color palette, global constants
    ├── config.py              # Subprocess runner (_run) and interactive DeadRoot[WiFi] menu
    ├── rcvr_wifi_pwds.py      # Tool 01: Saved Wi-Fi credential recovery
    ├── scan_ntwks.py          # Tool 02: Nearby Wi-Fi network discovery
    ├── deauth_attack.py       # Tool 03: Targeted 802.11 deauthentication
    ├── handshake_capture.py   # Tool 04: WPA/WPA2 4-way handshake capture
    ├── dict_attack.py         # Tool 05: Offline WPA/WPA2 dictionary cracking
    └── wifi_jamming.py        # Tool 06: Broadcast deauth / wireless jamming
```

### Control & Execution Flow

```mermaid
flowchart TD
    Core["src/core/__init__.py<br/>(OS Detection, Colors, VERSION, SCAN_TIMEOUT)"] --> Config["src/config.py<br/>(_run helper & menu)"]
    Config -->|"[01]"| T1["rcvr_wifi_pwds.py<br/>(netsh / NM / wpa_supplicant / Keychain)"]
    Config -->|"[02]"| T2["scan_ntwks.py<br/>(netsh / iwlist / airport)"]
    Config -->|"[03]"| T3["deauth_attack.py<br/>(deauth frames)"]
    Config -->|"[04]"| T4["handshake_capture.py<br/>(EAPOL .cap capture)"]
    Config -->|"[05]"| T5["dict_attack.py<br/>(aircrack-ng wordlist attack)"]
    Config -->|"[06]"| T6["wifi_jamming.py<br/>(broadcast deauth / jam)"]

    OCR["ocr/tesseract-ocr.py<br/>(Standalone OCR)"] --> Images["images/*.jpg"]
```

---

## Platform Support Matrix

| Feature / Module | Windows | Linux | macOS | Privilege Requirement |
| :--- | :---: | :---: | :---: | :--- |
| `[01]` Saved Wi-Fi Password Recovery | ✅ (`netsh`) | ✅ (NetworkManager & `wpa_supplicant`) | ⚠️ (`security`, partial output handling) | Admin / `root` / Keychain auth |
| `[02]` Scan Nearby Wi-Fi Networks | ⚠️ (`netsh`, signal regex expects `dBm`) | ✅ (`iwlist`) | ✅ (`airport -s`) | Standard / `root` for active scan |
| `[03]` Wi-Fi Deauthentication Attack | ❌ Explicitly unsupported | ⚠️ (requires monitor mode + binary name fix) | ⚠️ (requires monitor mode + binary name fix) | `root` + Monitor-mode NIC |
| `[04]` WPA/WPA2 Handshake Capture | ❌ No native `airodump-ng` | ⚠️ (requires monitor mode + binary name fix) | ⚠️ (requires monitor mode + binary name fix) | `root` + Monitor-mode NIC |
| `[05]` WPA/WPA2 Dictionary Attack | ✅ (with `aircrack-ng` in `PATH`) | ✅ (with `aircrack-ng`) | ✅ (with `aircrack-ng`) | Standard user |
| `[06]` Wi-Fi Jamming / Broadcast Deauth | ⚠️ Falls back to `nmcli` | ⚠️ (binary name fix needed) | ⚠️ (`airport -z`) | `root` + Monitor-mode NIC |
| OCR Extraction (`ocr/tesseract-ocr.py`) | ✅ (hardcoded Windows path) | ⚠️ (update `tesseract_cmd`) | ⚠️ (update `tesseract_cmd`) | Standard user |

> **Legend:** `✅` Implemented for platform · `⚠️` Implemented with caveats (see [Known Issues & Technical Debt](#known-issues--technical-debt)) · `❌` Unsupported

---

## Prerequisites

1. **Python `3.10` or higher** (required for `match`/`case` statements in `src/config.py`).
2. **Wireless Adapter Supporting Monitor Mode & Packet Injection** (for Linux/macOS active assessment modules: deauthentication, handshake capture, and jamming).
3. **External Tools (depending on modules used):**
   - **Linux:** `aircrack-ng`, `wireless-tools` (`iwlist`), `network-manager` (`nmcli`).
     ```bash
     sudo apt update && sudo apt install -y aircrack-ng wireless-tools network-manager
     ```
   - **macOS:** `aircrack-ng` via Homebrew (`brew install aircrack-ng`). Note that recent macOS versions restrict or deprecate the private `airport` CLI.
   - **OCR Module:** [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) installed (defaults to `C:\Program Files\Tesseract-OCR\tesseract.exe` in `ocr/tesseract-ocr.py`).

---

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/CryptoKingXavier/WiFi-Recon.git
   cd WiFi-Recon
   ```

2. **Create and activate a virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

### Running Standalone Credential Recovery

`src/rcvr_wifi_pwds.py` includes a `__main__` entry point. Because modules inside `src/` import `core` and `config` as top-level modules, run from `src/` or set `PYTHONPATH=src`:

```powershell
# Windows (elevated terminal recommended for full profile/key visibility)
$env:PYTHONPATH = "src"
python src/rcvr_wifi_pwds.py
```

```bash
# Linux / macOS (sudo required to read /etc/NetworkManager/system-connections/)
sudo PYTHONPATH=src python3 src/rcvr_wifi_pwds.py
```

### Launching the Interactive Menu

There is no root `main.py` launcher in the current repository. Once the `inputNum` import in `src/config.py` is resolved (see [Known Issues](#known-issues--technical-debt)), the interactive `DeadRoot[WiFi]` menu can be invoked via:

```bash
PYTHONPATH=src python3 -c "from config import menu; menu()"
```

### Running the OCR Script

Place the target image at `./images/FB_IMG_1796239768380.jpg` (or update the path in `ocr/tesseract-ocr.py`) and run from the repository root:

```bash
python ocr/tesseract-ocr.py
```

---

## Module Reference

### Core & Configuration (`src/core/`, `src/config.py`)

- **`src/core/__init__.py`**
  - Initializes `colorama` (`init(autoreset=True)`) with no-op fallback `Fore` and `Style` classes if `colorama` fails to import.
  - Exposes color constants: `R` (Red), `G` (Green), `Y` (Yellow), `B` (Blue), `C` (Cyan), `W` (White), `M` (Magenta), `RS` (Reset).
  - Detects host OS via `platform.system().lower()`: `OS_NAME`, `IS_WIN`, `IS_LNX`, `IS_MAC`.
  - Sets `VERSION = "1.0.0"` and `SCAN_TIMEOUT = 30`.

- **`src/config.py`**
  - `_run(cmd: str, shell: bool = True, timeout: int = SCAN_TIMEOUT)`: Wraps `subprocess.check_output(..., stderr=subprocess.STDOUT, timeout=timeout)` and decodes UTF-8 output (`errors="ignore"`). Returns `(-1, "", "TIMEOUT")` on `subprocess.TimeoutExpired` or `(-1, "", str(e))` on exceptions.
  - `menu()`: Renders the `DeadRoot[WiFi]` terminal box menu (`01`–`06`, `0` to exit) and dispatches to the corresponding module function.

---

### 01 — Saved Wi-Fi Password Recovery (`src/rcvr_wifi_pwds.py`)

Function: `recover_wifi_passwords()`

Extracts locally cached wireless network SSIDs and pre-shared keys (PSKs):
- **Windows:** Executes `netsh wlan show profiles`, extracts profile names matching `All User Profile\s+:\s+(.+)`, and queries `netsh wlan show profile "<profile>" key=clear` for `Key Content\s+:\s+(.+)`. Falls back to `[NO PASSWORD / OPEN]` if no key is present.
- **Linux:**
  - Scans `/etc/NetworkManager/system-connections/` files for `psk=(.+)`.
  - Scans `/etc/wpa_supplicant/` files for `ssid="(.+)"\s+psk="(.+)"`.
- **macOS:** Queries `security find-generic-password -wa "WiFi"` and splits `ssid:pwd` lines.

---

### 02 — Nearby Wi-Fi Network Scanner (`src/scan_ntwks.py`)

Function: `scan_networks()`

Discovers nearby wireless access points using OS-specific commands:
- **Windows:** `netsh wlan show networks mode=bssid`
- **Linux:** `iwlist scanning`
- **macOS:** `/System/Library/PrivateFrameworks/Apple80211.framework/Versions/Current/Resources/airport -s`

Parses lines containing `SSID` / `ESSID` and extracts signal strength matching `(-?\d+)\s*dBm` on lines containing `Signal level` or `signal:`.

---

### 03 — Wi-Fi Deauthentication Attack (`src/deauth_attack.py`)

Function: `deauth_attack()`

Sends IEEE 802.11 deauthentication frames against a target AP BSSID on Linux/macOS:
- Prompts for wireless interface (e.g., `wlan0`), target BSSID, and packet count (default: `100`).
- Executes `airplay-ng -0 {count} -a {bssid} {iface}` *(see [Known Issues](#known-issues--technical-debt) regarding `aireplay-ng` typo)*.
- Returns an unsupported notice on Windows.

---

### 04 — WPA/WPA2 Handshake Capture (`src/handshake_capture.py`)

Function: `handshake_capture()`

Captures 802.11 traffic to collect a WPA/WPA2 4-way EAPOL handshake:
- Prompts for interface (defaults to `wlan0` on Linux, `en0` on macOS) and target BSSID.
- Launches `airdump-ng -c all --bssid <target> -w handshake <iface>` *(see [Known Issues](#known-issues--technical-debt) regarding `airodump-ng` typo)* via `subprocess.Popen` for a `60`-second window (or until `KeyboardInterrupt`), then terminates the process and checks for `handshake-01.cap`.

---

### 05 — WPA/WPA2 Dictionary Attack (`src/dict_attack.py`)

Function: `dictionary_attack()`

Runs an offline wordlist attack against a captured WPA/WPA2 handshake:
- Prompts for target BSSID (`inputStr`) and validates an existing wordlist path (`inputFilepath`).
- Executes `aircrack-ng -a 2 -w <wordlist> -b <target> capture-01.cap` (`-a 2` targets WPA/WPA2).

---

### 06 — Wi-Fi Jamming / Broadcast Deauth (`src/wifi_jamming.py`)

Function: `beacon_flood()`

Disrupts wireless associations on a target interface until interrupted (`Ctrl+C`):
- **Linux:** Runs `airplay-ng --deauth 0 -a ff:ff:ff:ff:ff:ff {iface}` (continuous broadcast deauthentication; see [Known Issues](#known-issues--technical-debt)).
- **macOS:** Runs `airport -s {iface} -z 1`.
- **Fallback (other OS):** Runs `nmcli dev wifi beacon {iface}`.

---

### Auxiliary OCR Utility (`ocr/tesseract-ocr.py`)

Standalone script that configures `pytesseract.pytesseract.tesseract_cmd` to `C:\Program Files\Tesseract-OCR\tesseract.exe`, opens `./images/FB_IMG_1796239768380.jpg` with Pillow, and prints extracted text to stdout.

---

## Configuration & Code Style

- **Formatting (`ruff.toml`):** Uses 2-space indentation (`indent-width = 2`, `indent-style = "space"`).
  ```bash
  ruff format .
  ruff check .
  ```
- **Timeouts & Constants:** Adjust `SCAN_TIMEOUT` (default `30` seconds) and `VERSION` in [src/core/__init__.py](src/core/__init__.py).

---

## Security Considerations & Defensive Guidance

### Operational & Code Security Notes
- **Command Injection Surface:** `deauth_attack.py` and `wifi_jamming.py` pass user-supplied `iface` and `bssid` strings directly into `subprocess.run(..., shell=True)` / `Popen(..., shell=True)` without sanitization or argument-list isolation.
- **Plaintext Credential Exposure:** `rcvr_wifi_pwds.py` prints recovered Wi-Fi passwords directly to stdout in plaintext; avoid running in shared terminal sessions or logging stdout unencrypted.
- **Monitor Mode Prerequisite:** Active 802.11 injection (`aireplay-ng`) and sniffing (`airodump-ng`) require placing the wireless NIC into monitor mode (e.g., via `airmon-ng start <iface>`) before use.

### Defensive Countermeasures (Blue Team)
- **Protect Against Deauthentication & Broadcast Jamming:** Enable **802.11w (Protected Management Frames / PMF)** and transition to **WPA3-SAE**, which mandates PMF and prevents spoofed deauthentication frames.
- **Protect Against Offline Dictionary Attacks:** Use high-entropy, randomly generated passphrases (20+ characters) or **WPA2/WPA3-Enterprise (802.1X / EAP-TLS)** so there is no shared PSK vulnerable to offline wordlist cracking.
- **Protect Local Credential Stores:** Restrict local administrator/root access, enable full-disk encryption (BitLocker / LUKS / FileVault), and manage enterprise Wi-Fi profiles via MDM/802.1X certificates rather than shared PSKs.

---

## Known Issues & Technical Debt

An inspection of the current `v1.0.0` source files highlights the following bugs and mismatches to be aware of before running or extending the toolkit:

1. **Missing `inputNum` export in `src/core/__init__.py`:** `src/config.py` imports `inputNum` from `core`, but `core/__init__.py` does not define or re-export `pyinputplus.inputNum`, causing an `ImportError` when importing `src/config.py`.
2. **Inconsistent `_run()` return type:** `src/config.py`'s `_run()` returns a `str` on success and a 3-tuple `(-1, "", ...)` on timeout/exception. Callers in `scan_ntwks.py` and `rcvr_wifi_pwds.py` assume a `str` (`.splitlines()`, `re.findall`), which raises `AttributeError` or `TypeError` on command failure.
3. **Binary name typos in `aircrack-ng` commands:**
   - `src/deauth_attack.py` and `src/wifi_jamming.py` invoke `airplay-ng` instead of `aireplay-ng`.
   - `src/handshake_capture.py` invokes `airdump-ng` instead of `airodump-ng`.
4. **Capture filename mismatch between Tool 04 and Tool 05:** `handshake_capture.py` writes captures to `handshake` (`handshake-01.cap`), while `dict_attack.py` passes hardcoded `capture-01.cap` to `aircrack-ng`.
5. **Windows Wi-Fi scan signal parsing (`scan_ntwks.py`):** `netsh wlan show networks mode=bssid` reports signal quality as percentages (`Signal : XX%`), whereas `scan_ntwks.py` only prints networks matching `Signal level` / `signal:` with `dBm`. Additionally, `ssid` may be referenced before assignment if a signal line appears before an SSID line.
6. **macOS credential tally (`rcvr_wifi_pwds.py`):** The macOS branch prints parsed `ssid`/`pwd` pairs without appending to `saved`, causing the final summary to report `No saved WiFi passwords found.`.
7. **Function naming vs. implementation (`wifi_jamming.py`):** `beacon_flood()` executes a broadcast deauthentication attack on Linux (`--deauth 0 -a ff:ff:ff:ff:ff:ff`) rather than 802.11 beacon frame flooding (e.g., `mdk3`/`mdk4`).
8. **Hardcoded OCR paths (`ocr/tesseract-ocr.py`):** Both the Tesseract executable path (`C:\Program Files\Tesseract-OCR\tesseract.exe`) and target image path (`./images/FB_IMG_1796239768380.jpg`) are hardcoded.

---

## Contributing

1. Ensure code adheres to the 2-space formatting defined in [ruff.toml](ruff.toml).
2. Avoid committing sensitive captures (`.cap`, `.pcap`), wordlists, or local images (`images/` is excluded in [.gitignore](.gitignore)).
3. Prefer argument lists (`shell=False`) and explicit error handling when refactoring `subprocess` calls.
