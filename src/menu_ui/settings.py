"""Menu-only settings. Change these without touching the game config."""
from pathlib import Path
import config

TITLE = "IP, PLEASE"
WINDOW_WIDTH = 1120
WINDOW_HEIGHT = 800
RESIZABLE = True
BORDERLESS = True
FULLSCREEN = False

# All layout coordinates are measured on the original artwork.
BASE_WIDTH = 1400
BASE_HEIGHT = 1000
SRC = Path(__file__).resolve().parents[1]
FONT_PATH = SRC / config.FONT_PATH
FONT_NAME = config.FONT_NAME
BACKGROUND_PATH = SRC / config.SCREEN_PATH
BACKGROUND_TINT = (77, 99, 56)

GREEN = (60, 180, 40)
BRIGHT_GREEN = (115, 222, 83)
MUTED_GREEN = (90, 140, 73)
ORANGE = (255, 120, 50)
DIM_GREEN = (48, 90, 39)

BUTTON_WIDTH = 560
BUTTON_HEIGHT = 76
BUTTON_X = (BASE_WIDTH - BUTTON_WIDTH) / 2
BUTTON_TOP = 460  # Bottom edge of first button.
BUTTON_SPACING = 98
BUTTON_FONT_SIZE = 35
