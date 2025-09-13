import pygame as pg

WIDTH, HEIGHT = 800, 600

# COLORS
RED = 255, 0, 0
BLUE = 0, 0, 255
GREEN = 0, 255, 0
PINK = 255, 0, 255
BLACK = 0, 0, 0
WHITE = 255, 255, 255

running = True
answer = False
button_up = False
button_here = False
edit_mode = False
edited = False
user_text = ''

pg.init()
# CONSTANTS



# FONTS
Font_states = [". Bold", "-Regular", "-Black"]
FONT_NAMES = ["Chicoree Em", "SimplexSans", "ZalandoSans"]
fn = FONT_NAMES[0]

Audio = pg.mixer.music.load("Sonder.mp3")

papaflik = "dry-leaves-rustling.mp3"
pg.mixer.music.play(-1)

# DISPLAY
q = 0
screen = pg.display.set_mode((WIDTH, HEIGHT))
Edit_button = pg.image.load("icons\\Button4.png").convert()
pg.display.set_caption('Flashcardiom')

shortcuts =[pg.K_TAB, pg.K_INSERT, pg.K_ESCAPE, pg.K_PAGEUP, pg.K_PAGEDOWN, pg.K_NUMLOCK, pg.K_HOME, pg.K_LSHIFT, pg.K_RSHIFT, pg.K_LALT, pg.K_RALT]
clock = pg.time.Clock()



color = WHITE
rquest = open('Questions.txt', 'r+')
rans = open('Answers.txt', 'r+')




