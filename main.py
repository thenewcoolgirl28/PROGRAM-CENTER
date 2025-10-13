# A FLASHCARD APP.
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
# IMPORTS
import os, sys, Fonts, math
from Config import *
from spri import*
button.rect.x, button.rect.y = WIDTH,HEIGHT
save_button.rect.x, save_button.rect.y = WIDTH-740,HEIGHT-150
class Game():
    def __init__(s):
        # all the Game's instances are declared
        s.run: bool = True
        s.start: bool = True
        s.page1_running: bool = False
        s.quiz: bool = False
        s.scoreboard_page: bool = False
        s.add_clicked: bool = False
        s.test_clicked: bool = 0
        s.manual_clicked: bool = 0
        s.challenge_clicked: bool = 0
        s.q: int = 0
        s.score: int = 0
        s.txt_bound: int = len(mode.file)
        s.timer: int = 0
        s.FPS: int = 60
        s.screen = pg.display.set_mode((WIDTH, HEIGHT))
        s.screen_color = WHITE
    def filey(s, x,y, limit: int = 700):
        """ A method that updates the text file
         and delivers that file as an object"""
        usertxtlen = len(mode.user_text[0:])
        if mode.answer_mode is False:
            with open('Questions.txt', 'r') as qu:# this 'with' statement is for exposing its contents to be edited.
                lines = qu.readlines()
                try:
                    indcou = len(lines[s.q]) - 1
                except IndexError:
                    if (s.txt_bound - 1) < (len(mode.questions) - 1):
                        lines[-1] += '\ninsert text'
            if s.q == len(lines):
                s.q = len(lines) -1
            if mode.edit_mode is True: #  this is where the editing takes place
                if s.add_clicked and s.q == len(lines) - 1:
                    lines[-1] += '\n'  # lines[-1][:-1]+ '\n'
                if s.q == len(lines)-1:
                    if mode.add_mode is False:
                        lines[-1] = f'{mode.user_text + lines[-1][usertxtlen:]}' +''
                elif len(lines[s.q])-1 <= indcou and mode.add_mode is False:
                    lines[s.q] = f'{mode.user_text + lines[s.q][usertxtlen:-1]}'+ '\n'
                else:
                    if mode.add_mode is False:
                        lines[s.q] = f'{mode.user_text}'+'\n'
            with open('Questions.txt', 'w') as qu: # from here the edit is then applied to the buffer 
                qu.writelines(lines)
            with open('Questions.txt', 'r') as qu: # then it extracts contents from the buffer to the variable
                mode.file = qu.readlines()
        if mode.answer_mode is True:# it is the same process: for the answer file.
            with open('Answers.txt', 'r') as an:
                lines = an.readlines()
                try:
                    indcou = len(lines[s.q]) - 1
                except IndexError:
                    lines[-1] += '\ninsert' #indcou is the variable that analyzes   
            if s.q == len(lines):#the text in the end of the string list 'lines', therefore
                s.q = len(lines) - 1
            if mode.edit_mode is True:
                if s.add_clicked and s.q == len(lines) - 1:
                    lines[-1] += '\n'  # lines[-1][:-1]+ '\n'
                if s.q == len(lines)-1:
                    lines[-1] = f'{mode.user_text + lines[-1][usertxtlen:]}' +''
                elif len(lines[s.q])-1 <= indcou:
                    lines[s.q] = f'{mode.user_text + lines[s.q][usertxtlen:-1]}'+ '\n'
                else:
                    lines[s.q] = f'{mode.user_text}'+'\n'
            with open('Answers.txt', 'w') as an:
                an.writelines(lines)
            with open('Answers.txt', 'r') as an:
                mode.file = an.readlines()
        text = mode.file[s.q]
        txt = Text(screen, x, y, 18, text, s.q, True,limit, BLACK)
        #print(lines)
        #print('len',indcou)
        #print('type of text =', type(mode.user_text))
        return txt
    def draw(s):
        mouse_pos = pg.mouse.get_pos()
        screen.fill(s.screen_color)
        key = pg.key.get_pressed()
        counter = Text(screen, 755, 0, 30, f'{s.q+1}',0, False,None, BLACK)
        if s.start is True:
            s.screen_color = LBLUE
            screen.blit(start_button.image, start_button.rect)
            start_button.clicked = start_button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
            res_dict =start_button.test_button_click(mouse_pos, pg.mouse.get_pressed()[0], [pract_button.image_path[0], pract_button.image_path[-1]], 0, 131)
            test_image = res_dict['image']
            test_rect = res_dict['rect']
            s.test_clicked = res_dict['clicked']
            screen.blit(test_image, test_rect, (0, 0, 359, 130))
        if s.page1_running is True:
            if mode.answer_mode is True:
                s.screen_color = BLUE
                mode.file = mode.answers
            if not mode.answer_mode:
                s.screen_color = WHITE
                mode.file = mode.questions
            if mode.edit_mode is True:
                save_button.click_save(mouse_pos, pg.mouse.get_pressed()[0], [rquest, rans])
                screen.blit(save_button.image, save_button.rect, (0, 0, 359, 130))
                if s.q == len(mode.file)-1:
                    res_dict4 = start_button.add_button_click(mouse_pos, pg.mouse.get_pressed()[0], [
                        Spritesheet("icons\\+button.png").get_sprite(114, 19, 134, 93, WHITE),
                        Spritesheet("icons\\+button.png").get_sprite(477, 19, 134, 93, WHITE)], 500, 439)
                    add_image = res_dict4['image4']
                    add_rect = res_dict4['rect4']
                    s.add_clicked = res_dict4['clicked4']
                    screen.blit(add_image, add_rect, (0, 0, 360, 131))
                txt = s.filey((screen.get_width() // 2) - 85,(screen.get_height() // 2)-75)
            else:
                button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
                screen.blit(button.image, button.rect, (0, 0, 359, 130))
                key = pg.key.get_pressed()
                cancel_button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
                screen.blit(cancel_button.image, cancel_button.rect, (0, 0, 359, 130))
                if mode.edited == False:
                    txt = s.filey((screen.get_width() // 2) - 85,(screen.get_height() // 2)-75)
                else:
                    txt = s.filey((screen.get_width() // 2) - 85,(screen.get_height() // 2)-75)
            if txt.prg is (False or None):
                screen.blit(txt.txtsurf, txt.rect)
            screen.blit(counter.txtsurf, counter.rect)
        if s.quiz is True:
            s.screen_color = LPINK
            intro = Text(screen, 'middle', 200, 26, 'What type of Quiz?',s.q, False, None, YELLOW)
            scorer = Text(screen,650, 0, 30, f'Score:{round(s.score)}',s.q, False, None, CREAM)
            if (s.manual_clicked or s.challenge_clicked) == (False or 0):
                res_dict2 = start_button.manual_button_click(mouse_pos, pg.mouse.get_pressed()[0], [
                    Spritesheet("icons\\Button.png").get_sprite(0, 0, 359, 98, WHITE),
                    Spritesheet("icons\\Button.png").get_sprite(364, 0, 359, 98, WHITE)], 30, 262)
                manual_image = res_dict2['image2']
                manual_rect = res_dict2['rect2']
                s.manual_clicked = res_dict2['clicked2']
                res_dict3 = start_button.challenge_button_click(mouse_pos, pg.mouse.get_pressed()[0],
                    [Spritesheet("icons\\Button2.png").get_sprite(0, 0, 359, 98, WHITE),
                     Spritesheet("icons\\Button2.png").get_sprite(364, 0, 359, 98, WHITE)],409, 262)
                challenge_image = res_dict3['image3']
                challenge_rect = res_dict3['rect3']
                s.challenge_clicked = res_dict3['clicked3']
                cancel_button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
                screen.blit(intro.txtsurf, intro.rect)
                screen.blit(manual_image, manual_rect, (0, 0, 359, 130))
                screen.blit(challenge_image, challenge_rect, (0, 0, 359, 130))
                screen.blit(cancel_button.image, cancel_button.rect, (0, 0, 359, 130))
            if s.manual_clicked is True:
                if s.q == len(mode.file):
                    s.quiz = False
                    s.manual_clicked = False
                s.filey(30, 90, 350)
                Text(screen, 290, 300, 30, mode.user_text, 0, True, 450, BLACK)
                if mode.answer_mode is True:
                    s.screen_color = LBLUE
                if not mode.answer_mode:
                    s.screen_color = WHITE
                screen.blit(scorer.txtsurf, scorer.rect)
                cancel_button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
                screen.blit(cancel_button.image, cancel_button.rect, (0, 0, 359, 130))
            if s.challenge_clicked is True:
                user_input2 = Text(screen, 290, 300, 30, mode.user_text, 0, True, None, BLACK)
                s.screen_color = DCYAN
                if s.timer < 30:
                    s.timer += (1/s.FPS)
                    stopwatch = Text(screen, 'middle', 10, 30, f'{math.floor(s.timer)}', s.q, False, None, CREAM)
                    screen.blit(stopwatch.txtsurf, stopwatch.rect)
                    if user_input2.prg is (False or None):
                        screen.blit(user_input2.txtsurf, user_input2.rect)
                else:
                    if s.q < len(mode.file)-1:
                        s.timer = 0
                        s.q+=1
                        mode.user_text = ''
                    else:
                        s.quiz = False
                        s.challenge_clicked = False
                txt2 = s.filey((screen.get_width() // 2) - 85, 131, 700)
                txt2.color = WHITE
                screen.blit(scorer.txtsurf, scorer.rect)
                cancel_button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
                screen.blit(cancel_button.image, cancel_button.rect, (0, 0, 359, 130))
        if s.scoreboard_page is True:
            s.screen_color=PALE
            graded = ['Good Job!!', "You'll get there."]
            percent50 = math.ceil((len(mode.questions)-1)/2)
            current_score = Text(screen, 400, 100, 25, f'Score:{round(s.score)}', s.q, False, None, GREY)
            if s.score < percent50:
                idx = 1
            else:
                idx = 0
            grading = Text(screen, 340, 0, 30, graded,idx, False, None, GREY)
            screen.blit(current_score.txtsurf, current_score.rect)
            screen.blit(grading.txtsurf, grading.rect)
            cancel_button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
            screen.blit(cancel_button.image, cancel_button.rect, (0, 0, 359, 130))
        pg.display.flip()
        clock.tick(s.FPS)
    def start_menu(s):
        s.start = True
        cancel_button.clicked = False
        s.score = 0
        s.q = 0
        while s.start:
            try:
                s.draw()
            except IndexError:
                pass
            if start_button.clicked is True:
                s.start = False
            if s.test_clicked is True:
                s.start = False
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    s.start = False
                    s.run = False
    def page1(s):
        s.page1_running = True
        cancel_button.clicked = False
        button_here = False
        button_up = False
        while s.page1_running:
            s.draw()
            if (button.rect.x > (WIDTH - 359)):
                button.rect.x -= 1.5
                if (button.rect.x > (WIDTH - 359)):
                    button.rect.x -= 1.5
            if (button.rect.y > (HEIGHT - Edit_button.get_height() - 30)) and button_up is True:
                button.rect.y -= 1
                if (button.rect.y > (HEIGHT - Edit_button.get_height() - 30)) and button_up is True:
                    button.rect.y -= 1
            if (button.rect.x != (WIDTH - 359)) and (
                    button.rect.y != (HEIGHT - Edit_button.get_height() - 30)) and button_here is True:
                button.rect.x = (WIDTH - 359)
                button.rect.y = (HEIGHT - Edit_button.get_height() - 30)
                if button.rect.x <= (WIDTH - 359) and button.rect.y <= (HEIGHT - Edit_button.get_height() - 30):
                    button_here = True
                    button_up = False
            if s.q == s.txt_bound:
                s.q = s.txt_bound-1
            elif s.q <= -1:
                s.q = 0
            if cancel_button.clicked is True:
                s.page1_running = False
            for event in pg.event.get():
                key = pg.key.get_pressed()
                if event.type == pg.QUIT:
                    s.page1_running = False
                    s.run = False
                if event.type == pg.MOUSEMOTION:
                    if button_up is False and button_here is False:
                        button_up = True
                    if mode.answer_mode is True and s.q >= len(mode.answers):
                        s.q = s.txt_bound - 1
                    if mode.answer_mode is False and s.q >= len(mode.questions):
                        s.q = s.txt_bound - 1
                if event.type == pg.KEYDOWN:
                    key = pg.key.get_pressed()
                    if key[pg.K_BACKSPACE]:
                        mode.user_text = mode.user_text[:-1]
                    else:
                        if mode.edit_mode is True:
                            if not key[pg.K_RETURN]:
                                mode.user_text += event.unicode
                    try:
                        if key[pg.K_TAB] and mode.edit_mode is True:
                            mode.answer_mode = not mode.answer_mode
                            pg.mixer.Sound(papaflik).play(0)
                            mode.user_text = mode.user_text[:-1]
                    except IndexError:
                        print('The length of each answer is different from\n the length of each question.')
                    if key[pg.K_RIGHT]:
                        if mode.answer_mode is False and isinstance(mode.file, list):
                            if s.q < s.txt_bound-1 and s.q >= -s.txt_bound:
                                s.q += 1
                        if mode.answer_mode is True and isinstance(mode.file, list):
                            if s.q < s.txt_bound - 1 and s.q >= -s.txt_bound:
                                s.q += 1
                        mode.user_text = ''
                    if key[pg.K_LEFT]:
                        if mode.answer_mode is False and isinstance(mode.file, list):
                            if s.q > -s.txt_bound+1 and s.q <= s.txt_bound - 1:
                                s.q -= 1
                        if mode.answer_mode is True and isinstance(mode.file, list):
                            if s.q > -s.txt_bound+1 and s.q <= s.txt_bound - 1:
                                s.q -= 1
                        mode.user_text = ''
                    elif key[pg.K_SPACE]:
                        if mode.edit_mode is False:
                            mode.user_text = ''
                            mode.answer_mode = not mode.answer_mode
                            pg.mixer.Sound(f'Audio\\{papaflik}').play(0)
    def quiz_page(s):
        s.quiz = True
        s.manual_clicked = False
        s.challenge_clicked = False
        cancel_button.clicked = False
        mode.answer_mode = False
        mode.add_mode = False
        type = True
        completeinput = False
        s.test_clicked = False
        mode.user_text = ''
        while s.quiz:
            with open('Questions.txt', 'r') as qu:
                questions = qu.readlines()
            with open('Answers.txt', 'r') as an:
                answers = an.readlines()
            s.draw()
            if s.q < -s.txt_bound+1:
                s.q = -s.txt_bound+1
            elif s.q == s.txt_bound-1:
                s.q = s.txt_bound-1
            if cancel_button.clicked is True:
                s.quiz = False
            if completeinput is True:
                if mode.user_text == answers[s.q][:-1]:
                    s.score += 1
                    s.timer = 30
                    completeinput = False
                else:
                    s.score -= 1
                    s.timer = 30
                    completeinput = False
            if s.manual_clicked is True and type is False:
                if mode.user_text != answers[s.q][:-1]:
                    s.score -= 1
                    s.q += 1
                    mode.user_text = ''
                    type = True
                else:
                    s.score += 1
                    s.q += 1
                    mode.user_text = ''
                    type = True
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    s.quiz = False
                    s.run = False
                if event.type == pg.KEYDOWN:
                    key = pg.key.get_pressed()
                    if s.challenge_clicked is True or s.manual_clicked is True:
                        if s.manual_clicked is True and type is False:
                            if key[pg.K_TAB]:
                                mode.user_text = ''
                                mode.answer_mode = not mode.answer_mode
                                #pg.mixer.Sound(f'Audio\\{papaflik}').play(0)
                        if s.scoreboard_page is False:
                            if key[pg.K_BACKSPACE]:
                                mode.user_text = mode.user_text[:-1]
                            else:
                                text = mode.file[s.q].split(' ')
                                if not key[pg.K_RETURN] and not key[pg.K_TAB]:
                                    if s.manual_clicked is True and type is True:
                                        mode.user_text += event.unicode
                                    elif completeinput is False and s.challenge_clicked is True:
                                        mode.user_text += event.unicode
                                elif s.manual_clicked is True:
                                    type = not type
                                #an ongoing feature:Prime number amount checker
                                elif len(mode.user_text) >1 and not mode.user_text.isspace() and s.timer < 30 and s.challenge_clicked is True:
                                    completeinput = True
    def scoreboard(s):
        s.scoreboard_page = True
        cancel_button.clicked = False
        while s.scoreboard_page:
            s.draw()
            if s.q < -s.txt_bound+1:
                s.q = -s.txt_bound+1
            elif s.q > s.txt_bound-1:
                s.q = s.txt_bound-1
            if cancel_button.clicked is True:
                s.scoreboard_page = False
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    s.scoreboard_page = False
                    s.run = False
g = Game()
while g.run:
    if True in (start_button.clicked,g.test_clicked):
        if start_button.clicked:
            g.page1()

        if g.test_clicked:
            g.quiz_page()
    else:
        g.start_menu()
    if g.challenge_clicked is False:
        if g.quiz is False:
            if g.q < len(mode.file)-1 and g.scoreboard_page is False:
                g.start_menu()
            if g.q == len(mode.file)-1:
                g.scoreboard()
    if g.scoreboard_page is False:
        if cancel_button.clicked:
            g.timer = 0
            g.quiz_page()
pg.quit()
sys.exit()
