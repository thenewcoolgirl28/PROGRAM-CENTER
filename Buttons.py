from Config import *
from tkinter import messagebox
rquest = open('Questions.txt', 'r+')
rans = open('Answers.txt', 'r+')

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
            s.image = s.image_path[-1]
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
    def __init__(s, surface, x, y, size, txt):
        s.size = size


        #s.txt = txt

        s.update(txt)



        if x == 'middle':
            s.rect.x = (surface.get_width() // 2) - (s.txtw // 2)
        if y == 'middle':
            s.rect.y = (surface.get_height() // 2) - (s.txth // 2)
        else:
            s.rect.x = x
            s.rect.y = y


    def line_splitter(s):
        if isinstace(s.text.split(), list):
            line = s.text.split('\n')


    def update(s, txt):
        s.txt = txt
        s.font = pg.font.Font(f'Fonts\\{FONT_NAMES[2]}', s.size)
        if isinstance(s.txt, list) is False:
            s.txtsurf = s.font.render(s.txt, False, BLACK)
        else:
            s.txtsurf = s.font.render(s.txt[q], False, BLACK)
        s.rect = s.txtsurf.get_rect()
        s.txtw = s.rect.width
        s.txth = s.txtsurf.get_height()


mode = Mode()

save_button = Save([Spritesheet("icons\\Button6.png").get_sprite(0, 0, 359, 131, WHITE),Spritesheet("icons\\Button6.png").get_sprite(364, 0, 359, 131, WHITE)],screen)
button = Edit([Spritesheet("icons\\Button4.png").get_sprite(0, 0, 359, 131, WHITE),Spritesheet("icons\\Button4.png").get_sprite(364, 0, 359, 131, WHITE)],screen)