import pygame as pg
import os
import sys


def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


WIDTH, HEIGHT = 800, 600

# COLORS
RED = 255, 0, 0
ORANGE = 255, 192, 0
PALE = 250, 224, 192
LCREAM =240, 224, 180
CREAM = 255, 224, 176
BEIGE = 240, 200, 128
BROWN = 96, 56, 32
YELLOW = 255, 255, 0
DYELLOW = 224, 224, 0
LBLUE = 0,255,255
BLUE = 0, 0, 255
DBLUE = 0,0,192
DDBLUE = 0,0, 176
CYAN = 0,192,192
DCYAN = 0, 112, 112
GREEN = 0, 255, 0
LLPINK = 255, 112, 255
LPINK = 255,96,255
PINK = 255, 0, 255
BLACK = 0, 0, 0
GREY = 96, 96, 96
WHITE = 255, 255, 255

# BOOL FOR MODE
running = True
answer = False
button_up = False
button_here = False
edit_mode = False
add_mode = False
edited = False
user_text = ''
pg.init()

# FONTS
Font_states = [". Bold", "-Regular", "-Black"]
FONT_NAMES = ["Chicoree Em", "SimplexSans", "ZalandoSans"]
fn = FONT_NAMES[0]
# AUDIO

Audio = "Sonder.mp3"
papaflik = "dry-leaves-rustling.mp3"

# DISPLAY
screen = pg.display.set_mode((WIDTH, HEIGHT))
Edit_button = pg.image.load(resource_path(os.path.join("icons","Button4.png")))
pg.display.set_caption('Flashcardiom')
pg.display.set_icon(pg.image.load(resource_path(os.path.join("icons","icon.png"))))
shortcuts =[pg.K_TAB, pg.K_INSERT, pg.K_ESCAPE, pg.K_PAGEUP, pg.K_PAGEDOWN, pg.K_NUMLOCK, pg.K_HOME, pg.K_LSHIFT, pg.K_RSHIFT, pg.K_LALT, pg.K_RALT]
clock = pg.time.Clock()
color = WHITE
rans = open(resource_path(os.path.join('Answers.txt')), 'r+')
ans = rans.read()
