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
answer = False
# FONTS
FONT_NAMES = ["LucySaid.ttf", "AnandaBlack.ttf", "RandomWednesday.ttf"]
Audio = pg.mixer.music.load("Sonder.mp3")
#pg.mixer.music.play(0)

# DISPLAY
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption('Flashcardiom')
clock = pg.time.Clock()
q = 0

color = WHITE
rquest = open('Questions.txt', 'r')
rans = open('Answers.txt', 'r')




questions = rquest.read().split(', ')
answers= rans.read().split(', ')
file = questions

class Text():
    def __init__(s, surface, x, y, size):
        s.size = size
        s.update()


        if x == 'middle':
            s.rect.x = (surface.get_width() // 2) - (s.txtw // 2)
        if y == 'middle':
            s.rect.y = (surface.get_height() // 2) - (s.txth // 2)

    def update(s):
        s.font = pg.font.Font(f'Fonts\\{FONT_NAMES[2]}', s.size)
        s.txtsurf = s.font.render(file[q], False, BLACK)
        s.rect = s.txtsurf.get_rect()
        s.txtw = s.rect.width
        s.txth = s.txtsurf.get_height()






def draw():
    txt = Text(screen, 'middle', 'middle', 30)
    screen.fill(color)
    screen.blit(txt.txtsurf, txt.rect)
    print(txt.size, txt.txtw)


while running:

    draw()
    if answer is True:
        color = BLUE
        file = answers

    if not answer:
        color = WHITE
        file = questions
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        if event.type == pg.KEYDOWN:
            key = pg.key.get_pressed()
            if key[pg.K_RETURN]:
                if q < len(questions) - 1:
                    q += 1
            elif key[pg.K_BACKSPACE]:
                if q > -len(questions) + 1:
                    q -= 1
            elif key[pg.K_SPACE]:
                answer = not answer


    pg.display.update()
    clock.tick(60)

pg.quit()
sys.exit()