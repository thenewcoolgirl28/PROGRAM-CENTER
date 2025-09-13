# A FLASHCARD APP.
# See PyCharm help at https://www.jetbrains.com/help/pycharm/

# IMPORTS

from Config import *
from spri import*

import sys, Fonts



if mode.answer_mode is True:
#    mode.file = answers
    mode.user_text = mode.file[q]


button.rect.x, button.rect.y = WIDTH,HEIGHT

save_button.rect.x, save_button.rect.y = WIDTH-740,HEIGHT-150
def filey():

    for idx in mode.file[q]: #repeat the length of the file element's text times

        if mode.answer_mode is False:
            rquest.seek(int(mode.pos))
            if mode.edited is True:
                rquest.write(mode.user_text)
                rquest.flush()

        if mode.answer_mode is True:
            rans.seek(int(mode.pos))
            if mode.edited is True:
                rans.write(mode.user_text)
                rans.flush()


    usertxtlen = len(mode.user_text[0:])
    filetxt = mode.file[q][usertxtlen:]
    text = (mode.user_text+filetxt)

    txt = Text(screen, 'middle', 'middle', 18, text, True)
    return txt

def draw():
    counter = Text(screen, 770, 0, 30, f'{q+1}')
    screen.fill(color)
    response = None
    if mode.edit_mode is True:
        save_button.click_save(mouse_pos, pg.mouse.get_pressed()[0])
        screen.blit(save_button.image, save_button.rect, (0, 0, 359, 130))
        txt = filey()

    else:
        button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
        screen.blit(button.image, button.rect, (0, 0, 359, 130))
        if mode.edited == False:
            txt = filey()
        else:
            txt = filey()

    if txt.prg is (False or None):
        screen.blit(txt.txtsurf, txt.rect)

        screen.blit(counter.txtsurf, counter.rect)

while running:
    mouse_pos = pg.mouse.get_pos()
    #filey(WHITE, user_text, file)


    if mode.answer_mode is True:
        color = BLUE
        mode.file = mode.answers

    if not mode.answer_mode:
        color = WHITE
        mode.file = mode.questions

    draw()
    if (button.rect.x > (WIDTH-359)):
        button.rect.x -= 1.5

    if (button.rect.y > (HEIGHT-Edit_button.get_height()-30)) and button_up is True:
        button.rect.y -= 1

    if (button.rect.x != (WIDTH-359)) and (button.rect.y != (HEIGHT-Edit_button.get_height()-30)) and button_here is True:
        button.rect.x = (WIDTH-359)
        button.rect.y = (HEIGHT-Edit_button.get_height()-30)

    if button.rect.x <= (WIDTH-359) and button.rect.y <= (HEIGHT-Edit_button.get_height()-30):
        button_here = True
        button_up = False

    if q < -3:
        q = -3
    elif q > 3:
        q = 3

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.MOUSEMOTION:

            if button_up is False and button_here is False:
                button_up = True
        if mode.answer_mode is True and q >= len(mode.answers):
            q = len(mode.answers) - 1

        if event.type == pg.KEYDOWN:
            key = pg.key.get_pressed()
            if mode.edit_mode is True:
                edited = True

            if key[pg.K_BACKSPACE]:
                mode.user_text = mode.user_text[:-1]
            else:
                if len(mode.user_text) < len(mode.file[q][:-1]) and mode.edit_mode is True:

                    mode.user_text += event.unicode





            if key[pg.K_TAB]:
                mode.answer_mode = not mode.answer_mode
                #pg.mixer.Sound(papaflik).play(0)
                mode.user_text = mode.user_text[:-1]
            if key[pg.K_RIGHT]:
                if mode.answer_mode is False:
                   if q < len(mode.questions) -1 and q >= -len(mode.questions):
                        q += 1
                if mode.answer_mode is True and isinstance(mode.answers, list):
                    if q < len(mode.answers) - 1 and q >= -len(mode.answers):
                        q += 1
                mode.user_text = ''
            if key[pg.K_LEFT]:
                if mode.answer_mode is False:
                    if q > -len(mode.questions) +1 and q <= len(mode.questions) - 1:
                        q -= 1
                if mode.answer_mode is True and isinstance(mode.answers, list):
                    if q > -len(mode.answers) and q <= len(mode.answers) - 1:
                        q -= 1
                mode.user_text = ''

            elif key[pg.K_SPACE]:
                if mode.edit_mode is False:
                    mode.user_text = ''
                    mode.answer_mode = not mode.answer_mode
                    pg.mixer.Sound(papaflik).play(0)
    pg.display.flip()
    clock.tick(60)
pg.quit()
sys.exit()
    pg.display.flip()
    clock.tick(60)
pg.quit()
sys.exit()
