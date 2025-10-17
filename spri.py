import os
from Config import *
from tkinter import messagebox


rquest = open(resource_path(os.path.join('Questions.txt')), 'r+')
rans = open(resource_path(os.path.join('Answers.txt')), 'r+')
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
    wspace = font.size(' ')[0]
    collection = [word.split(' ') for word in txt.splitlines()]
    x, y = pos
    for lines in collection:
        for words in lines:
            word_surface = font.render(words, False, color, color2)
            word_width, word_height = word_surface.get_size()
            w, h = word_width,word_height
            x,y =middle_pos(window, x, y, w, h)
            if x + word_width+ wspace >= limit:
                x = pos[0]
                y += word_height
            window.blit(word_surface, (x, y))
            x += (w + wspace)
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
        with open(resource_path(os.path.join('Questions.txt')), 'r'):
            s.questions = rquest.readlines()
        with open(resource_path(os.path.join('Answers.txt')), 'r'):
            s.answers = rans.readlines()
        s.file = s.questions
        s._edit_mode = edit_mode
        s._edited = edited
        s._answer_mode = answer
        s._user_text = user_text
        s._file = s.file
        s._add_mode = add_mode
    @property
    def add_mode(s):
        return s._add_mode
    @add_mode.setter
    def add_mode(s, value):
        s._add_mode = value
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
                s.rect.x = (surface.get_width() // 2) - 359//2 #229
            if y == 'middle':
                s.rect.y = (surface.get_height() // 2) - (s.image.get_height() // 2) #288
    def click_save(s,pos, pressed, openfile: list = None):
        if s.rect.collidepoint(pos):
            s.image = s.image_path[1]
            if pressed:
                mode.edited = True
                mode.edit_mode =  False
                #mode.add_mode = False
                messagebox.showinfo("Update.", "Successfully saved changes to text file.")
                if openfile is not None:
                    for file in openfile:
                        file_fd = file.fileno()
                        file.flush()
                        os.fsync(file_fd)
                        file.close
                return True
            return False
        else:
            s.image = s.image_path[0]
        return False
class Start():
    def __init__(s, image_path: list, surface, directions=None):
        s.image_path = image_path
        s.image = s.image_path[0]
        s.rect = s.image.get_rect()
        s.w, s.h = s.image.get_size()
        s.clicked = False
        pg.sprite.Sprite.__init__(s)
        if directions is not None:
            x = directions[0]
            y = directions[1]
            if x == 'middle':
                s.rect.x = (surface.get_width() // 2) - s.image.get_width()//2
            if y == 'middle':
                s.rect.y = (surface.get_height() // 2) - (s.image.get_height() // 2)
            if x != 'middle':
                s.rect.x = directions[0]
            if y != 'middle':
                s.rect.y = directions[1]
    def button_click(s,pos, pressed):
        """create a function for the current assigned button variable"""
        if s.rect.collidepoint(pos):
            s.image = s.image_path[-1]
            if pressed:
                s.clicked = True
                return True
            return False
        else:
            s.image = s.image_path[0]
        return False
    @classmethod
    def test_button_click(cls, pos, pressed, image_path: list, x, y):
        """create a function for the current assigned button variable"""
        cls.image = image_path[-1]
        cls.rect = cls.image.get_rect()
        cls.rect.x = x
        cls.rect.y = y
        cls.clicked = False
        if cls.rect.collidepoint(pos):
            cls.image = image_path[-1]
            if pressed:
                cls.clicked = True
        else:
            cls.image = image_path[0]
        return {'image':cls.image, 'rect':cls.rect, 'clicked':cls.clicked}

    @classmethod
    def add_button_click(cls, pos, pressed, image_path: list, x, y):
        """create a function for the current assigned button variable"""
        cls.image = image_path[-1]
        cls.rect = cls.image.get_rect()
        cls.rect.x = x
        cls.rect.y = y
        cls.clicked = False
        if cls.rect.collidepoint(pos):
            cls.image = image_path[-1]
            if pressed:
                cls.clicked = True
                mode.add_mode = True
        else:
            cls.image = image_path[0]
        return {'image4':cls.image, 'rect4':cls.rect, 'clicked4':cls.clicked}
    @classmethod
    def manual_button_click(cls, pos, pressed, image_path: list, x, y):
        """create a function for the current assigned button variable"""
        cls.image = image_path[0]
        cls.rect = cls.image.get_rect()
        cls.rect.x = x
        cls.rect.y = y
        cls.clicked = False
        if cls.rect.collidepoint(pos):
            cls.image = image_path[-1]
            if pressed:
                cls.clicked = True
        else:
            cls.image = image_path[0]
        return {'image2':cls.image, 'rect2':cls.rect, 'clicked2':cls.clicked}
    @classmethod
    def challenge_button_click(cls, pos, pressed, image_path: list, x, y):
        """create a BUTTON function for the current assigned button variable"""
        cls.image = image_path[0]
        cls.rect = cls.image.get_rect()
        cls.rect.x = x
        cls.rect.y = y
        cls.clicked = False
        if cls.rect.collidepoint(pos):
            cls.image = image_path[-1]
            if pressed:
                cls.clicked = True
        else:
            cls.image = image_path[0]
        return {'image3':cls.image, 'rect3':cls.rect, 'clicked3':cls.clicked}
class Cancel():
    def __init__(s, image_path, surface, directions=None):
        s.image_path = image_path
        s.image = s.image_path[0]
        s.rect = s.image.get_rect()
        s.w, s.h = s.image.get_size()
        s.clicked = False
        pg.sprite.Sprite.__init__(s)
        if directions is not None:
            x = directions[0]
            y = directions[1]
            if x == 'middle':
                s.rect.x = (surface.get_width() // 2) - 359//2
            if y == 'middle':
                s.rect.y = (surface.get_height() // 2) - (s.image.get_height() // 2)
        else:
            s.rect.x = 0
            s.rect.y = surface.get_height() - s.h
    def button_click(s,pos, pressed):
        if s.rect.collidepoint(pos):
            start_button.clicked = False
            s.image = s.image_path[-1]
            if pressed:
                s.clicked = True
                return True
            return False
        else:
            s.image = s.image_path[0]
        return False
class Practice():
    def __init__(s, image_path, surface, directions=None):
        s.image_path = image_path
        s.image = s.image_path[0]
        s.rect = s.image.get_rect()
        s.w, s.h = s.image.get_size()
        s.clicked = False
        pg.sprite.Sprite.__init__(s)
        if directions is not None:
            x = directions[0]
            y = directions[1]
            if x == 'middle':
                s.rect.x = (surface.get_width() // 2) - 359//2
            if y == 'middle':
                s.rect.y = (surface.get_height() // 2) - (s.image.get_height() // 2)
        else:
            s.rect.x = 0
            s.rect.y = surface.get_height() - s.h
    def button_click(s,pos, pressed):
        if s.rect.collidepoint(pos):
            s.image = s.image_path[-1]
            if pressed:
                s.clicked = True
                return True
            return False
        else:
            s.image = s.image_path[0]
        return False
class Text():
    def __init__(s, surface, x, y, size, txt, idx, paragraph: bool= None, limitw:int = None,  color: int=None, bg: int=None):
        s.size = size
        s.font = pg.font.Font(resource_path(os.path.join("Fonts","OFL",f"{fn}","fonts","otf",f'{fn}{Font_states[0]}.otf')), s.size)
        s.win = surface
        s.idx=idx
        s.txt = txt
        s.limitw = limitw
        s.prg= paragraph
        s.color, s.bg = color, bg
        s.x, s.y = x, y
        s.update()
    def make_parag(s, color=None, bg=None):
        if s.limitw is None:
            s.limitw = 700
        if isinstance(s.txt, list) and (color is None) and (bg is None):
            display_text(s.win, s.txt[s.idx], [s.x, s.y], s.font, BLACK, None, s.limitw)
        elif not(isinstance(s.txt, list)):
            display_text(s.win, s.txt, [s.x, s.y], s.font, BLACK, None, s.limitw)
    def craft_original_txt(s, color=None, bg=None):
        if not(color is None):
            if isinstance(s.txt, list):
                if s.idx <= -len(s.txt):
                    s.idx = -len(s.txt)+1
                if s.idx >= len(s.txt):
                    s.idx = len(s.txt)-1
                s.txtsurf = s.font.render(s.txt[s.idx], False, color, bg)
            else:
                s.txtsurf = s.font.render(s.txt, False, color, bg)
        s.rect = s.txtsurf.get_rect()
        if s.x == 'middle':
            s.x = (s.win.get_width() // 2) - (s.txtsurf.get_width() // 2)
            s.rect.x = s.x
        if s.y == 'middle':
            s.y = (s.win.get_height() // 2) - (s.txtsurf.get_height() // 2)
            s.rect.y = s.y
        else:
            s.rect.x = s.x
            s.rect.y = s.y
    def update(s):
        if s.prg is True:
            s.make_parag(s.color, s.bg)
        elif s.prg is False:
            s.craft_original_txt(s.color, s.bg)
mode = Mode()

pract_button = Practice([Spritesheet(resource_path(os.path.join("icons","Button7.png"))).get_sprite(0, 0, 359, 131, WHITE),Spritesheet(resource_path(os.path.join("icons","Button7.png"))).get_sprite(363, 0, 359, 131, WHITE)],screen)
cancel_button = Cancel([Spritesheet(resource_path(os.path.join("icons","Button5.png"))).get_sprite(0, 0, 359, 131, WHITE),Spritesheet(resource_path(os.path.join("icons","Button5.png"))).get_sprite(363, 0, 359, 131, WHITE)],screen)
start_button = Start([Spritesheet(resource_path(os.path.join("icons","Button3.png"))).get_sprite(0, 0, 359, 131, WHITE),Spritesheet(resource_path(os.path.join("icons","Button3.png"))).get_sprite(363, 0, 359, 131, WHITE)],screen, [0,0])
save_button = Save([Spritesheet(resource_path(os.path.join("icons","Button6.png"))).get_sprite(0, 0, 359, 131, WHITE),Spritesheet(resource_path(os.path.join("icons","Button6.png"))).get_sprite(363, 0, 359, 131, WHITE)],screen)
button = Edit([Spritesheet(resource_path(os.path.join("icons","Button4.png"))).get_sprite(0, 0, 359, 131, WHITE),Spritesheet(resource_path(os.path.join("icons","Button4.png"))).get_sprite(364, 0, 359, 131, WHITE)],screen)
