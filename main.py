# A FLASHCARD APP.
# See PyCharm help at https://www.jetbrains.com/help/pycharm/

# IMPORTS
import pygame as pg
import sys, Fonts

pg.init()

# CONSTANTS
WIDTH,HEIGHT = 800,600

# COLORS
RED = 255,0,0
BLUE = 0,0,255
GREEN = 0,255,0
PINK = 255,0,255
BLACK = 0,0,0
WHITE = 255,255,255
running = True

# FONTS
FONT_NAMES = ["LucySaid.ttf", "AnandaBlack.ttf"]
Audio = pg.mixer.music.load("Sonder.mp3")
pg.mixer.music.play(0)

# DISPLAY
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption('Flashcardiom')
clock = pg.time.Clock()


class Text():
    def __init__(self, x, y):
        self.font = pg.font.Font(f'Fonts\\{FONT_NAMES[0]}', 50)
        self.txtsurf = self.font.render('Who was the first astronaut that set foot on the moon?', False, BLACK)
        self.rect = self.txtsurf.get_rect()
        txtw = self.txtsurf.get_width()
        txth = self.txtsurf.get_height()
        x,y = self.rect.topleft
        if x == 'middle':
            x = (WIDTH//2) - (txtw//2)


def draw():
    txt = Text('middle', 0)
    screen.blit(txt.txtsurf, txt.rect)


while running:
    screen.fill(WHITE)
    draw()

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    pg.display.flip()
    clock.tick(60)

pg.quit()
sys.exit()