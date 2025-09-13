from Config import *
from tkinter import messagebox
rquest = open('Questions.txt', 'r+')
rans = open('Answers.txt', 'r+')
window_width, window_height = screen.get_size()


def middle_pos(window, x, y, width, height):
    window_width, window_height = window.get_size()
    mid, mid2 = (window_width - width) // 2, (window_height // 2) - (height // 2)
    if x == 'middle':
        x = (mid - (width + 10))
        if mode.answer_mode is True:
            x = mid
    if y == 'middle':
        y = mid2
    else:
        x = x
        y = y
    return x, y
def display_text(window, txt, pos, font, color, color2, limit):

    collection = [word.split(' ') for word in txt.splitlines()]
    wspace = font.size(' ')[0]
    x, y = pos


    for lines in collection:
        for words in lines:
            word_surface = font.render(words, False, color, color2)
            word_width, word_height = word_surface.get_size()
            w, h = ((window_width // 2.52) - (word_width // 2)), (window_height // 2) - (word_height // 2)
            x, y =middle_pos(window, x, y, word_width, word_height)

            if x + word_width >= limit:
                x = w
                y += word_height
            window.blit(word_surface, (x, y))
            x += (word_width + wspace)
        x = pos[0]
        y += word_height

class Spritesheet():
    def __init__(s, surface):
        s.sheet = pg.image.load(surface).convert()

    def get_sprite(s, x, y, width, height, colorkey=None):
        sprite = pg.Surface([width, height])
        sprite.blit(s.sheet, (0,0), (x, y,width, height))
        sprite.set_colorkey(colorkey)
        return sprite


class Mode():
    def __init__(s):
        s.questions = rquest.read().split('(/)')
        s.answers = rans.read().split('(/)')

        s.file = s.questions
        s._edit_mode = edit_mode
        s._edited = edited
        s._answer_mode = answer
        s._user_text = user_text
        s._file = s.file

        s._pos = 0

    @property
    def edit_mode(s):
        return s._edit_mode

    @edit_mode.setter
    def edit_mode(s, value):
        s._edit_mode = value

    @property
    def edited(s):
        return s._edited

    @edited.setter
    def edited(s, value):
        s._edited = value

    @property
    def answer_mode(s):
        return s._answer_mode

    @answer_mode.setter
    def answer_mode(s, value):
        s._answer_mode = value

    @property
    def file(s):
        return s._file

    @file.setter
    def file(s, value):
        s._file = value

    @property
    def user_text(s):
        return s._user_text

    @user_text.setter
    def user_text(s, value):
        s._user_text = value

    @property
    def pos(s):
        return s._pos

    @pos.setter
    def pos(s, value):
        s._pos = value

class Edit():
    def __init__(s,image_path, surface, directions=None):
        s.image_path = image_path
        s.image = s.image_path[0]
        s.rect = s.image.get_rect()
        pg.sprite.Sprite.__init__(s)

        if directions is not None:
            x = directions[0]
            y = directions[1]
            if x == 'middle':
                s.rect.x = (surface.get_width() // 2) - 359//2
            if y == 'middle':
                s.rect.y = (surface.get_height() // 2) - (s.image.get_height() // 2)
    def button_click(s,pos, pressed):
        if s.rect.collidepoint(pos):
            s.image = s.image_path[-1]
            if pressed:
                mode.edit_mode = True

                return True
            return False
        else:
            s.image = s.image_path[0]
        return False

class Save():
    def __init__(s, image_path, surface, directions=None):
        s.image_path = image_path
        s.image = s.image_path[0]
        s.rect = s.image.get_rect()
        pg.sprite.Sprite.__init__(s)

        if directions is not None:
            x = directions[0]
            y = directions[1]
            if x == 'middle':
                s.rect.x = (surface.get_width() // 2) - 359//2
            if y == 'middle':
                s.rect.y = (surface.get_height() // 2) - (s.image.get_height() // 2)


    def click_save(s,pos, pressed):
        if s.rect.collidepoint(pos):
            s.image = s.image_path[1]
            if pressed:
                mode.edited = True
                mode.edit_mode =  False
                messagebox.showinfo("Update.", "Successfully saved changes to text file.")
                return True
            return False
        else:
            s.image = s.image_path[0]
        return False

class Text():
    def __init__(s, surface, x, y, size, txt, paragraph: bool= None):
        s.size = size
        s.font = pg.font.Font(f'Fonts\\OFL\\{fn}\\fonts\\otf\\{fn}{Font_states[0]}.otf', s.size)
        s.win = surface
        s.txt = txt
        s.prg= paragraph

        s.x, s.y = x, y
        s.update()

    def make_parag(s, color=None, bg=None):
        if isinstance(s.txt, list) and (color is None) and (bg is None):
            display_text(s.win, s.txt[q], [s.x, s.y], s.font, BLACK, None, 700)
        elif not(isinstance(s.txt, list)):
            display_text(s.win, s.txt, [s.x, s.y], s.font, BLACK, None, 700)

        print(s.x, s.y, s.prg)
    def craft_original_txt(s, color=None, bg=None):
        if not(color is None) and not(bg is None):
            s.txtsurf = s.font.render(s.txt, False, color, bg)
        else:
            s.txtsurf = s.font.render(s.txt, False, BLACK)
        s.rect = s.txtsurf.get_rect()
        if s.x == 'middle':
            s.x = (s.win.get_width() // 2) - (s.txtsurf.get_width() // 2)
        if s.y == 'middle':
            s.y = (s.win.get_height() // 2) - (s.txtsurf.get_height() // 2)
        else:
            s.rect.x = s.x
            s.rect.y = s.y
        print('craft_orig is running.')


    def update(s):
        if s.prg is True:
            s.make_parag()
        elif s.prg is False:
            s.craft_original_txt()











mode = Mode()

save_button = Save([Spritesheet("icons\\Button6.png").get_sprite(0, 0, 359, 131, WHITE),Spritesheet("icons\\Button6.png").get_sprite(363, 0, 359, 131, WHITE)],screen)
button = Edit([Spritesheet("icons\\Button4.png").get_sprite(0, 0, 359, 131, WHITE),Spritesheet("icons\\Button4.png").get_sprite(364, 0, 359, 131, WHITE)],screen)
