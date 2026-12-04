# Import dependencies
import platform

# Colorama helpers
try:
  from colorama import init, Fore, Style

  init(autoreset=True)
except:

  class Fore:
    RED = GREEN = YELLOW = BLUE = MAGENTA = CYAN = WHITE = ""
    RESET = ""

  class Style:
    RESET_ALL = ""
    BRIGHT = ""
    DIM = ""
    NORMAL = ""


# Terminal Color Configuration
R, G, Y, B, C, W, M, RS = (
  Fore.RED,
  Fore.GREEN,
  Fore.YELLOW,
  Fore.BLUE,
  Fore.CYAN,
  Fore.WHITE,
  Fore.MAGENTA,
  Style.RESET_ALL,
)

# Operating System Detection
OS_NAME = platform.system().lower()
IS_WIN, IS_LNX, IS_MAC = (
  (OS_NAME == "windows"),
  (OS_NAME == "linux"),
  (OS_NAME == "darwin"),
)

# Basic Configuration
VERSION = "1.0.0"
SCAN_TIMEOUT = 30
