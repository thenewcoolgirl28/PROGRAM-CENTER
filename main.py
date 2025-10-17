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
        s.music_on = True
        s.hasnl = False
        s.q: int = 0
        s.score: int = 0
        s.txt_bound: int = len(mode.file)
        s.time_bound= 60
        s.timer: int = 0
        s.FPS: int = 60
        s.screen = pg.display.set_mode((WIDTH, HEIGHT))
        s.screen_color = WHITE
    def filey(s, x,y, limit: int = 700):
        """A method that updates the text file changes
         and delivers an edited file as an object"""
        with open(resource_path(os.path.join('Answers.txt')), 'r') as an: #this 'with' statement is for exposing its contents
            alines = an.readlines() # to insert 'insert text into a variable 'alines'
            if s.hasnl is False and len(alines) < 2:
                alines += f"{'insert text'}" + '\ninsert text'
            if len(alines) > 1:
                s.hasnl = True
        with open(resource_path(os.path.join('Answers.txt')), 'w') as an: # writes whatever is the parameter to the file with newlines
            an.writelines(alines)
            s.hasnl = False
        usertxtlen = len(mode.user_text[0:])
        if mode.answer_mode is False:# it is the same with question
            with open(resource_path(os.path.join('Questions.txt')), 'r') as qu:#
                lines = qu.readlines()
                try:
                    indcou = len(lines[s.q]) - 1
                except IndexError:
                    if (s.txt_bound - 1) < (len(mode.answers) - 1) and s.hasnl is True:
                        lines[-1] += '\ninsert text'
                if s.hasnl is False and len(lines) < 2:
                    lines += f"{'insert text'}"+'\ninsert text'
                if len(lines) > 1:
                    s.hasnl = True
            if mode.edit_mode is True: #  this is where the editing takes place
                if s.add_clicked is True and s.q == s.txt_bound - 1:
                    lines[-1] += '\n'
                    s.add_clicked = False
                if s.q == len(lines)-1:
                    if mode.add_mode is False:
                        lines[-1] = f'{mode.user_text + lines[-1][usertxtlen:]}' +''
                elif len(lines[s.q])-1 <= indcou and mode.add_mode is False:
                    lines[s.q] = f'{mode.user_text + lines[s.q][usertxtlen:-1]}'+ '\n'
                else:
                    if mode.add_mode is False:
                        lines[s.q] = f'{mode.user_text}'+'\n'
            with open(resource_path(os.path.join('Questions.txt')), 'w') as qu: # from here the edit is then applied to the file
                qu.writelines(lines)
            with open(resource_path(os.path.join('Questions.txt')), 'r') as qu: # then it extracts contents from the file to the variable
                mode.file = qu.readlines()
                s.txt_bound = len(mode.file)
        if mode.answer_mode is True:# it is the same process: for the answer file.
            with open(resource_path(os.path.join('Answers.txt')), 'r') as an:
                lines = an.readlines()
                try:
                    indcou = len(lines[s.q]) - 1
                except IndexError: # instead of index error add to the last sentence a newline and insert text
                    if (s.txt_bound - 1) < (len(mode.questions) - 1) and s.hasnl is True:
                        lines[-1] += '\ninsert text'
                if mode.edit_mode is True:  # this is where the editing takes place
                    if s.add_clicked is True and s.q == s.txt_bound - 1: # after the add button is clicked make a newline
                        lines[-1] += '\n'
                        s.add_clicked = False
                    if s.q == len(lines) - 1:
                        if mode.add_mode is False:
                            lines[-1] = f'{mode.user_text + lines[-1][usertxtlen:]}' + ''
                    elif len(lines[s.q]) - 1 <= indcou and mode.add_mode is False:
                        lines[s.q] = f'{mode.user_text + lines[s.q][usertxtlen:-1]}' + '\n'
                    else:
                        if mode.add_mode is False:
                            lines[s.q] = f'{mode.user_text}' + '\n'
                with open(resource_path(os.path.join('Answers.txt')), 'w') as an:  # from here the edit is then applied to the file from the buffer representitive: 'lines'
                    an.writelines(lines)
                with open(resource_path(os.path.join('Answers.txt')), 'r') as an:  # then it extracts all sentences from the file to the variable as a list
                    mode.file = an.readlines()
                    s.txt_bound = len(mode.file)
        text = mode.file[s.q]
        txt = Text(screen, x, y, 18, text, s.q-1, True,limit, BLACK)
        return txt
    def draw(s): # draws all the buttons and has some incrementing variables
        mouse_pos = pg.mouse.get_pos()
        screen.fill(s.screen_color)
        counter = Text(screen, 755, 0, 30, f'{s.q+1}',0, False,None, BLACK) # counter is used to show which flashcard you are on by number
        if s.start is True: # this statement specifically will only effect the start menu function
            s.screen_color = LBLUE
            # start button blitting and assignation
            screen.blit(start_button.image, start_button.rect)
            start_button.clicked = start_button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
            # test (practice) button blitting and assignation
            res_dict =start_button.test_button_click(mouse_pos, pg.mouse.get_pressed()[0], [pract_button.image_path[0], pract_button.image_path[-1]], 0, 131)
            test_image = res_dict['image']
            test_rect = res_dict['rect']
            s.test_clicked = res_dict['clicked']
            screen.blit(test_image, test_rect, (0, 0, 359, 130))
        if s.page1_running is True:# this statement specifically will only effect the page function
            if mode.answer_mode is True:
                s.screen_color = BLUE
                mode.file = mode.answers
            if not mode.answer_mode:
                s.screen_color = WHITE
                mode.file = mode.questions
            if mode.edit_mode is True:
                save_button.click_save(mouse_pos, pg.mouse.get_pressed()[0], [rquest, rans])
                screen.blit(save_button.image, save_button.rect, (0, 0, 359, 130))
                txt = s.filey((screen.get_width() // 2) - 85,(screen.get_height() // 2)-75)
                if s.q == s.txt_bound-1 and s.q != -1:
                    res_dict4 = start_button.add_button_click(mouse_pos, pg.mouse.get_pressed()[0], [
                        Spritesheet(resource_path(os.path.join("icons","+button.png"))).get_sprite(114, 19, 134, 93, WHITE),
                        Spritesheet(resource_path(os.path.join("icons","+button.png"))).get_sprite(477, 19, 134, 93, WHITE)], 500, save_button.rect.y+23)
                    add_image = res_dict4['image4']
                    add_rect = res_dict4['rect4']
                    s.add_clicked = res_dict4['clicked4']
                    screen.blit(add_image, add_rect, (0, 0, 360, 131))
            else:
                button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
                screen.blit(button.image, button.rect, (0, 0, 359, 130))
                cancel_button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
                cancel_button.rect.y = button.rect.y
                screen.blit(cancel_button.image, cancel_button.rect, (0, 0, 359, 130))
                if mode.edited == False:
                    txt = s.filey((screen.get_width() // 2) - 85,(screen.get_height() // 2)-75)
                else:
                    txt = s.filey((screen.get_width() // 2) - 85,(screen.get_height() // 2)-75)
            print('add clicked', s.add_clicked, 's.q=', s.q)
            if txt.prg is (False or None):
                screen.blit(txt.txtsurf, txt.rect)
            screen.blit(counter.txtsurf, counter.rect)
        if s.quiz is True:# this statement specifically will only effect the quiz page function
            s.screen_color = LPINK
            intro = Text(screen, 'middle', 200, 26, 'What type of Quiz?',s.q, False, None, YELLOW)
            scorer = Text(screen,650, 0, 30, f'Score:{round(s.score)}',s.q, False, None, CREAM)
            if (s.manual_clicked or s.challenge_clicked) == (False or 0):
                res_dict2 = start_button.manual_button_click(mouse_pos, pg.mouse.get_pressed()[0], [
                    Spritesheet(resource_path(os.path.join("icons","Button.png"))).get_sprite(0, 0, 359, 98, WHITE),
                    Spritesheet(resource_path(os.path.join("icons","Button.png"))).get_sprite(364, 0, 359, 98, WHITE)], 30, 262)
                manual_image = res_dict2['image2']
                manual_rect = res_dict2['rect2']
                s.manual_clicked = res_dict2['clicked2']
                res_dict3 = start_button.challenge_button_click(mouse_pos, pg.mouse.get_pressed()[0],
                    [Spritesheet(resource_path(os.path.join("icons","Button2.png"))).get_sprite(0, 0, 359, 98, WHITE),
                     Spritesheet(resource_path(os.path.join("icons","Button2.png"))).get_sprite(364, 0, 359, 98, WHITE)],409, 262)
                challenge_image = res_dict3['image3']
                challenge_rect = res_dict3['rect3']
                s.challenge_clicked = res_dict3['clicked3']
                cancel_button.button_click(mouse_pos, pg.mouse.get_pressed()[0])
                screen.blit(intro.txtsurf, intro.rect)
                screen.blit(manual_image, manual_rect, (0, 0, 359, 130))
                screen.blit(challenge_image, challenge_rect, (0, 0, 359, 130))
                screen.blit(cancel_button.image, cancel_button.rect, (0, 0, 359, 130))
            if s.manual_clicked is True:# this statement specifically will only effect
                if s.q == s.txt_bound: # what is in quiz after (casual test is clicked) menu function
                    s.quiz = False
                    s.q = s.txt_bound-1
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
            if s.challenge_clicked is True:# this statement specifically will only effect
                Text(screen, 290, 300, 30, mode.user_text, 0, True, None, BLACK)# what is in quiz after (Challenge button is clicked) menu function
                s.screen_color = DCYAN
                if s.timer < s.time_bound:
                    s.timer += (1/s.FPS)
                    stopwatch = Text(screen, 'middle', 10, 30, f'{math.floor(s.timer)}', s.q, False, None, CREAM)
                    screen.blit(stopwatch.txtsurf, stopwatch.rect)
                else: #if timer is less than set seconds,
                    if s.q < s.txt_bound-1: # if the current flashcard is less than the list's length -1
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
                key = pg.key.get_pressed()
                if event.type == pg.QUIT:
                    s.start = False
                    s.run = False
                if event.type == pg.KEYDOWN:
                    if key[pg.K_ESCAPE]:
                        s.music_on = not s.music_on
    def page1(s):
        s.page1_running = True
        cancel_button.clicked = False
        button_here = False
        button_up = False
        while s.page1_running:
            s.draw()
            if button_up is False:
                button.rect.x = WIDTH
                button.rect.y = HEIGHT
            if (button.rect.y > (HEIGHT - Edit_button.get_height() - 30)) and button_up is True:
                button.rect.y -= 3.7
                if button.rect.x > (WIDTH - 359):
                    button.rect.x -= 8.7
            if (button.rect.x != (WIDTH - 359)) and \
                (button.rect.y != (HEIGHT - Edit_button.get_height() - 30)) and button_here is True:
                button.rect.x = (WIDTH - 359)
                button.rect.y = (HEIGHT - Edit_button.get_height() - 30)
                if button.rect.x <= (WIDTH - 359) and button.rect.y <= (HEIGHT - Edit_button.get_height() - 30):
                    button_here = True
                    button_up = False
            if s.q <0:
                s.q = 0
            if mode.answer_mode is True and s.q > s.txt_bound and s.hasnl is True:
                s.q = s.txt_bound-1
            if mode.answer_mode is False and s.q > s.txt_bound and s.hasnl is True:
                s.q = s.txt_bound - 1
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
                            pg.mixer.Sound(resource_path(os.path.join("Audio",f"{papaflik}"))).play(0)
                            mode.user_text = mode.user_text[:-1]
                    except IndexError:
                        print('The length of each answer is different from\n the length of each question.')
                    if key[pg.K_RIGHT]:
                        if mode.answer_mode is False and isinstance(mode.file, list):
                            if s.q < s.txt_bound-1:
                                s.q += 1
                        if mode.answer_mode is True and isinstance(mode.file, list):
                            if s.q < s.txt_bound - 1:
                                s.q += 1
                        mode.user_text = ''
                    if key[pg.K_LEFT]:
                        if mode.answer_mode is False and isinstance(mode.file, list):
                            if s.q <= s.txt_bound - 1:
                                s.q -= 1
                        if mode.answer_mode is True and isinstance(mode.file, list):
                            if s.q <= s.txt_bound - 1:
                                s.q -= 1
                        mode.user_text = ''
                    elif key[pg.K_SPACE]:
                        if mode.edit_mode is False:
                            mode.user_text = ''
                            mode.answer_mode = not mode.answer_mode
                            s.hasnl = not s.hasnl
                            pg.mixer.Sound(resource_path(os.path.join("Audio",f'{papaflik}'))).play(0)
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
            with open(resource_path(os.path.join('Questions.txt')), 'r') as qu:
                questions = qu.readlines()
            with open(resource_path(os.path.join('Answers.txt')), 'r') as an:
                answers = an.readlines()
            s.draw()
            if s.q < -s.txt_bound+1:
                s.q = 0
            elif s.q >= s.txt_bound-1 and s.hasnl is False:
                s.q = s.txt_bound-2
            if cancel_button.clicked is True:
                s.quiz = False
            if completeinput is True:
                if mode.user_text == answers[s.q][:-1]:# if user's text is the same s the answer for the question. (for after challenge button)
                    s.score += 1
                    s.timer = s.time_bound
                    completeinput = False
                else:
                    s.score -= 1
                    s.timer = s.time_bound
                    completeinput = False
            if s.manual_clicked is True and type is False:
                if s.q < s.txt_bound:
                    if mode.user_text != answers[s.q][:-1]:# if user's text is the different from the answer for the question. (for after casual button)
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
                                mode.file[s.q].split(' ')
                                if not key[pg.K_RETURN] and not key[pg.K_TAB]:
                                    if s.manual_clicked is True and type is True:
                                        mode.user_text += event.unicode
                                    elif completeinput is False and s.challenge_clicked is True:
                                        mode.user_text += event.unicode
                                elif s.manual_clicked is True:
                                    type = not type
                                elif len(mode.user_text) >1 and not mode.user_text.isspace() and s.timer < s.time_bound and s.challenge_clicked is True:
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
    if g.music_on is True:
        pg.mixer.music.load(resource_path(os.path.join("Audio",Audio)))
        pg.mixer.music.play(-1)
    else:
        pg.mixer.music.unload()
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
    for event in pg.event.get():
        if event.type == pg.QUIT:
            g.quiz = False
            g.start = False
            g.scoreboard_page = False
            g.run = False
pg.quit()
sys.exit()
