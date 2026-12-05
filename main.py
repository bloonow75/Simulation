#
#
#
#


import pygame
import os, sys, subprocess
import random
venv_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".venv", "Scripts", "python.exe")
if os.path.exists(venv_py) and os.path.abspath(sys.executable) != os.path.abspath(venv_py):
    sys.exit(subprocess.call([venv_py, os.path.abspath(__file__)]))



pygame.init()


icon = pygame.image.load("assets/icon.png")
simulation_logo = pygame.image.load("assets/logo.png")
pygame.display.set_icon(icon)


frame7_parts = [pygame.image.load("assets/frames/frame7_motif/part3_1.png"), pygame.image.load("assets/frames/frame7_motif/part3_2.png"),
                pygame.image.load("assets/frames/frame7_motif/part4_left1.png"), pygame.image.load("assets/frames/frame7_motif/part4_middle1.png"),
                pygame.image.load("assets/frames/frame7_motif/part4_right1.png"), pygame.image.load("assets/frames/frame7_motif/part4_top1.png")]

frame7 = [pygame.image.load("assets/frames/frame7_motif/part1.png"), pygame.image.load("assets/frames/frame7_motif/part2.png"),
          pygame.image.load("assets/frames/frame7_motif/part3.png"), pygame.image.load("assets/frames/frame7_motif/part4.png"),
          pygame.image.load("assets/frames/frame7_motif/part5.png")]
macedonian_text_frame = [pygame.image.load("assets/frames/frame0/macedonian.png"), pygame.image.load("assets/frames/frame1/macedonian.png"), pygame.image.load("assets/frames/frame2/macedonian.png"),
pygame.image.load("assets/frames/frame3/macedonian.png"), pygame.image.load("assets/frames/frame4/macedonian.png"),  pygame.image.load("assets/frames/frame5/macedonian.png") , pygame.image.load("assets/frames/frame6/macedonian.png")  ,
pygame.image.load("assets/frames/frame7_motif/macedonian.png")    , pygame.image.load("assets/frames/frame8/macedonian.png")  , pygame.image.load("assets/frames/frame9/image.png")                                                                                                                                                      ]
english_text_frame = [pygame.image.load("assets/frames/frame0/english.png"), pygame.image.load("assets/frames/frame1/english.png"), pygame.image.load("assets/frames/frame2/english.png"),
pygame.image.load("assets/frames/frame3/english.png") , pygame.image.load("assets/frames/frame4/english.png")  , pygame.image.load("assets/frames/frame5/english.png")  , pygame.image.load("assets/frames/frame6/english.png")   ,
pygame.image.load("assets/frames/frame7_motif/english.png"), pygame.image.load("assets/frames/frame8/english.png")  , pygame.image.load("assets/frames/frame9/image.png")               ]
picture_frame = [pygame.image.load("assets/frames/frame0/frame.png"), pygame.image.load("assets/frames/frame1/frame.png"), pygame.image.load("assets/frames/frame2/frame.png"),
pygame.image.load("assets/frames/frame3/frame.png"), pygame.image.load("assets/frames/frame4/frame.png") , pygame.image.load("assets/frames/frame5/frame.png")  , pygame.image.load("assets/frames/frame6/frame.png"),  frame7 ,
    pygame.image.load("assets/frames/frame8/frame.png") , pygame.image.load("assets/frames/frame9/frame.png")        ]

red_bg = pygame.image.load("assets/frames/frame7_motif/bg.png")

pygame.mixer.music.load("assets/music/simulation1.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)


walk_sfx = [pygame.mixer.Sound("assets/sfx/grass/walk1.wav"), pygame.mixer.Sound("assets/sfx/grass/walk2.wav"), pygame.mixer.Sound("assets/sfx/grass/walk3.wav")]
walkwood_sfx = [pygame.mixer.Sound("assets/sfx/wood/walkwood1.wav"), pygame.mixer.Sound("assets/sfx/wood/walkwood2.wav"), pygame.mixer.Sound("assets/sfx/wood/walkwood3.wav")]

tree_png = pygame.image.load("assets/land/tree.png")
tree_png = pygame.transform.scale_by(tree_png, 13)

inter_sfx = pygame.mixer.Sound("assets/sfx/player/interaction/achieve.mp3")
open_sfx = pygame.mixer.Sound("assets/sfx/player/interaction/interact.wav")
close_sfx = pygame.mixer.Sound("assets/sfx/player/interaction/close.mp3")
click_sfx = pygame.mixer.Sound("assets/sfx/player/interaction/click.wav")
click_sfx.set_volume(0.5)

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Simulation - Etwinning project")
clock = pygame.time.Clock()

background_outside = pygame.image.load("assets/land/bg.png").convert_alpha()
background_outside = pygame.transform.scale(background_outside, (1280, 720))

floor = pygame.image.load("assets/land/floor.png")
floor = pygame.transform.scale_by(floor, 5)


pl_txr = [pygame.image.load("assets/player/default0.png").convert_alpha() , 
            pygame.image.load("assets/player/default1.png").convert_alpha() ,
            pygame.image.load("assets/player/default0.png").convert_alpha() ,
            pygame.image.load("assets/player/default2.png").convert_alpha()]

museum_txr = pygame.image.load("assets/land/museum.png")
museum_txr = pygame.transform.scale_by(museum_txr, 5)

inside_bg = pygame.image.load("assets/land/background.png")
inside_bg = pygame.transform.scale_by(inside_bg, 5)
hud = pygame.image.load("assets/player/hud.png").convert_alpha()
#Faded Dark Screen
faded_Black = pygame.Surface((1280, 720), pygame.SRCALPHA)
faded_Black.fill((0,0,0,190))

faded_black_button = pygame.Surface((256, 64), pygame.SRCALPHA)
faded_black_button.fill((0,0,0,125))

start_button = pygame.image.load("assets/buttons/menu/button_start.png")

menu_play = pygame.image.load("assets/buttons/menu/button_play.png")
menu_settings = pygame.image.load("assets/buttons/menu/button_settings.png")
menu_quit = pygame.image.load("assets/buttons/menu/button_quit.png")
settings_lang = pygame.image.load("assets/buttons/menu/button_language.png")
settings_lang_mkd = pygame.image.load("assets/buttons/menu/mkd_lang.png")
settings_lang_eng = pygame.image.load("assets/buttons/menu/eng_lang.png")

test_text = pygame.image.load("assets/frames/frame0/macedonian.png")
test_text = pygame.transform.scale_by(test_text, 0.4)

scroll_button = pygame.transform.scale_by(pygame.image.load("assets/buttons/scroll_button.png"), 2.5)
scroll_leader = pygame.transform.scale_by(pygame.image.load("assets/buttons/scroll_leader.png"), 2.5)




walking = False
look = "right"
x_player = 560
x = 0
player_is_outside = True

pl_txr_trn = 0

frame_txr = pygame.image.load("assets/land/frame.png")






test_png = pygame.image.load("assets/land/pictures/test.png")
test_png = pygame.transform.scale_by(test_png, 3)

press_e = pygame.image.load("assets/buttons/press_e.png")
press_e = pygame.transform.scale_by(press_e, 0.7)

press_space = pygame.image.load("assets/buttons/press_space.png")
press_space = pygame.transform.scale_by(press_space, 0.7)


wood_particle = pygame.image.load("assets/player/particles/wood_particle.png")
grass_particle = pygame.image.load("assets/player/particles/grass_particle.png")


class particle:
    def __init__(self,x,y,type, velocity, bounces):
        self.x = x
        self.y = y
        self.type = type
        self.velocity = velocity
        self.bounces = bounces
        
    def draw(self):
        if self.type == "wood":
            screen.blit(pygame.transform.scale_by(wood_particle, 4), (self.x, self.y))
        elif self.type == "grass":
            screen.blit(pygame.transform.scale_by(grass_particle, 4), (self.x, self.y))

particles = []

class frame:
    def __init__(self, order, x_times, y):
        self.order = order
        self.y = y
        self.x = self.order * x_times
        
    def draw_frame(self):
        self.frame_txr = pygame.transform.scale_by(frame_txr, 3)
        screen.blit(self.frame_txr, (self.x + x + 1280 ,self.y))
        if len(picture_frame) - 1 >= self.order - 1:
            if self.order != 8:
                screen.blit(pygame.transform.scale(picture_frame[self.order - 1], (162,210)), (self.x + x + 1280 + 15 ,self.y + 15))
            if self.order == 8:
                for self.i in range(len(frame7)):
                    screen.blit(pygame.transform.scale(frame7[self.i], (162,210)), (self.x + x + 1280 + 15 ,self.y + 15))
frms = []

for i in range(10):
    frms.append(frame(i + 1, 640, 300))


controls_png = pygame.image.load("assets/buttons/controls.png")
Music_png = [pygame.image.load("assets/buttons/Music_on.png"), pygame.image.load("assets/buttons/Music_off.png")]
SFX_png = [pygame.image.load("assets/buttons/SFX_on.png"), pygame.image.load("assets/buttons/SFX_off.png")]

music = True
SFX_music = True


leaf_png = pygame.image.load("assets/particles/leaf.png")
leaf_png = pygame.transform.scale_by(leaf_png, 2)
x_leaf = 0

cloud_pngs = [pygame.image.load("assets/land/clouds/cloud1.png"), pygame.image.load("assets/land/clouds/cloud2.png"), 
              pygame.image.load("assets/land/clouds/cloud3.png"), pygame.image.load("assets/land/clouds/cloud4.png")
              ,pygame.image.load("assets/land/clouds/cloud5.png")]

class clouds:
    def __init__(self):
        self.texture = cloud_pngs[random.randint(0,4)]
        self.x = 2560
        self.y = random.randint(-50, 400)
        self.speed = random.uniform(1.0,3.0)
        self.size_by = random.randint(3,7)
    def draw(self):
        screen.blit(pygame.transform.scale_by(self.texture, self.size_by), (self.x + x, self.y))
        self.x -= self.speed
        if self.x < -1000:
            self.x = 2560
            self.texture = cloud_pngs[random.randint(0,4)]
            self.size_by = random.randint(3,7)
            self.speed = random.uniform(1.0,3.0)

cloud = []
for i in range(5):
    cloud.append(clouds())
    cloud[i].x = random.randint(0, 2560)

male_npc = [pygame.image.load("assets/npc/male_walking_left/male_left_walk0.png"), 
            pygame.image.load("assets/npc/male_walking_left/male_left_walk1.png"),
            pygame.image.load("assets/npc/male_walking_left/male_left_walk0.png"), pygame.image.load("assets/npc/male_walking_left/male_left_walk2.png")]
female_npc = [pygame.image.load("assets/npc/female_walking_left/female_left_walk0.png"), 
              pygame.image.load("assets/npc/female_walking_left/female_left_walk1.png"),
                pygame.image.load("assets/npc/female_walking_left/female_left_walk0.png"),pygame.image.load("assets/npc/female_walking_left/female_left_walk2.png")]

greetings = [pygame.image.load("assets/npc/greet_fingers.png"), pygame.image.load("assets/npc/greet_heart.png"), pygame.image.load("assets/npc/greet_smile.png")
             , pygame.image.load("assets/npc/greet_thumbs.png")]

female_english_greet = [pygame.mixer.Sound("assets/npc/female_greeting/english/cool.wav"), pygame.mixer.Sound("assets/npc/female_greeting/english/hello.wav"),
                        pygame.mixer.Sound("assets/npc/female_greeting/english/hows it doin.wav"), pygame.mixer.Sound("assets/npc/female_greeting/english/sup.wav")
                        , pygame.mixer.Sound("assets/npc/female_greeting/english/welcome back.wav")]

male_english_greet = [pygame.mixer.Sound("assets/npc/male_greeting/english/Cool.wav"), pygame.mixer.Sound("assets/npc/male_greeting/english/Hello.wav"),
                        pygame.mixer.Sound("assets/npc/male_greeting/english/Hows it doin.wav"), pygame.mixer.Sound("assets/npc/male_greeting/english/Sup.wav")
                        , pygame.mixer.Sound("assets/npc/male_greeting/english/Welcome back.wav")]

male_macedonian_greet = [pygame.mixer.Sound("assets/npc/male_greeting/macedonian/Ej.wav"), pygame.mixer.Sound("assets/npc/male_greeting/macedonian/Kako e.wav"),
                        pygame.mixer.Sound("assets/npc/male_greeting/macedonian/Kul.wav"), pygame.mixer.Sound("assets/npc/male_greeting/macedonian/Ubavo.wav")
                        , pygame.mixer.Sound("assets/npc/male_greeting/macedonian/Zdravo.wav")]

female_macedonian_greet = [pygame.mixer.Sound("assets/npc/female_greeting/macedonian/Ej.wav"), pygame.mixer.Sound("assets/npc/female_greeting/macedonian/Kako e.wav"),
                        pygame.mixer.Sound("assets/npc/female_greeting/macedonian/Kul.wav"), pygame.mixer.Sound("assets/npc/female_greeting/macedonian/Ubavo.wav")
                        , pygame.mixer.Sound("assets/npc/female_greeting/macedonian/Zdravo.wav")]














class npc:
    def __init__(self, x, y, gender: str, speed):
        self.x = x
        self.y = y
        self.speed = speed
        self.side = "left"
        self.calculated_coords = False
        self.goto_x = None
        self.wait = 0
        self.gender = gender
        self.texture_turn = 0
        self.greeted = False
        self.greet_texture = None
        self.greet_texture_time = 0
        if self.gender != "male" and self.gender != "female":
            self.gender = "male"

    def choose_side(self):
        if abs(self.x - self.goto_x) <= 5:
            self.x = self.goto_x
            
            
            return "still"
        elif self.goto_x > self.x:
            return "right"
        elif self.goto_x < self.x:
            return "left"
        

    def calculate_coords(self):
        if self.calculated_coords == False:
            self.calculated_coords = True
            self.goto_x = random.randint(1280, 8200)
        if abs(self.x - self.goto_x) <= 20:
            self.wait += 1
        if self.wait >= random.randint(200,600):
            self.wait = 0
            self.calculated_coords = False
        

    def walk(self):
        self.calculate_coords()
        if abs(x_player - (self.x + x)) <= 50 and random.randint(1, 200) == 75 and self.greeted == False:
            self.greeted = True
            self.greet_texture = greetings[random.randint(0, 3)]
            self.greet_texture_time = 0
            self.goto_x = self.x
            if self.gender == "female" and SFX_music == True:
                if lang == "eng":
                    female_english_greet[random.randint(0,4)].play()
                if lang == "mkd":
                    female_macedonian_greet[random.randint(0,4)].play()
            if self.gender == "male" and SFX_music == True:
                if lang == "eng":
                    male_english_greet[random.randint(0,4)].play()
                if lang == "mkd":
                    male_macedonian_greet[random.randint(0,4)].play()
                
                    

        if self.greet_texture_time <= 300 and self.greeted == True:
            screen.blit(pygame.transform.scale_by(self.greet_texture, 4), (self.x + x + 20, self.y - 80))
            self.greet_texture_time += 1
        if self.greet_texture_time > 300:
            self.greet_texture_time = 0
            self.greeted = False
            
            
        
        if self.x < self.goto_x: 
            self.x += self.speed
            
        elif self.x > self.goto_x: 
            self.x -= self.speed
            
        self.texture_turn += 0.1
        if self.texture_turn > 4:
            self.texture_turn = 0
        

    def draw(self):
        if player_is_outside == False:
            self.walk()
            if self.gender == "male":
                if self.choose_side() == "left":
                    screen.blit(pygame.transform.scale_by(male_npc[int(self.texture_turn)], 5), (self.x + x, self.y))
                elif self.choose_side() == "right":
                    screen.blit(pygame.transform.flip(pygame.transform.scale_by(male_npc[int(self.texture_turn)], 5), True, False), (self.x + x , self.y))
                elif self.choose_side() == "still":
                    screen.blit(pygame.transform.scale_by(male_npc[int(0)], 5), (self.x + x, self.y))
            if self.gender == "female":
                if self.choose_side() == "left":
                    screen.blit(pygame.transform.scale_by(female_npc[int(self.texture_turn)], 5), (self.x + x, self.y))
                elif self.choose_side() == "right":
                    screen.blit(pygame.transform.flip(pygame.transform.scale_by(female_npc[int(self.texture_turn)], 5), True, False), (self.x + x, self.y))
                elif self.choose_side() == "still":
                    screen.blit(pygame.transform.scale_by(female_npc[int(0)], 5), (self.x + x, self.y))

npcs = []

for i in range(random.randint(10,20)):
    if random.randint(0,1) == 0:
        npcs.append(npc(random.randint(1280, 8300), 600, "female", random.randint(1,6)))
    else:
        npcs.append(npc(random.randint(1280, 8300), 600, "male",random.randint(1,6)))



class leaf:
    def __init__(self, x, y, rotation, turn):
        self.x = x
        self.y = y
        self.rotation = rotation
        self.turn = turn

particles_to_remove = []

space_key_down = 0

main_menu1 = True
game_launched = False
game_launch_delay = 0
x_player = -100

leafs = []
leafs_to_remove = []

mouse_click_delay = 0
lang_select_set = False
settings_menu = False
main_menu = False
esc_but_time = 0

lang = "eng"
text_scroll_velocity = 0
scrolled = 0
text_scroll = 0

inspect_closed = True
inspect_time = 0
inspect_frame = None
inspect = False
pl_intsou = False
current_frame = 0
music_in = False

walking_out = False

run = True
while run:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    

    if game_launched == False and x_player <= 560 and main_menu1 == False:
        walking = True
        if pl_txr_trn == 0:
            pl_txr_trn = 1
        pl_txr_trn += 0.1
        look = "right"
        if x_player <= 960:
            x_player += 5
        if pl_txr_trn > 4:
            pl_txr_trn = 0
        if round(pl_txr_trn, 1) == int(pl_txr_trn) * 4:
            if player_is_outside == True:
                walk_sfx_ = random.choice(walk_sfx)
                walk_sfx_.set_volume(random.random())
                if SFX_music == True: walk_sfx_.play()
                particles.append(particle(x_player, 640, "grass", -10, 0))
    elif game_launched == False and x_player >= 560:
        game_launched = True
    keys = pygame.key.get_pressed()
    walking_out = False
    if walking == False:
        pl_txr_trn = 0
    if not keys[pygame.K_a] or keys[pygame.K_LEFT] or not keys[pygame.K_d] or keys[pygame.K_RIGHT] and game_launched == True:
            walking = False   
    if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and inspect == False and main_menu == False and game_launched == True:
        walking = True
        if pl_txr_trn == 0:
            pl_txr_trn = 1
        pl_txr_trn += 0.1
        look = "right"
        if x_player <= 960:
            x_player += 5
        if x_player > 960:
            walking_out = True
            if x_player + 80 >= 8320 + x:
                x_player -= 5
                x += 5
            if not (keys[pygame.K_a] or keys[pygame.K_LEFT]) and (keys[pygame.K_d] or keys[pygame.K_RIGHT]):
                x -= 5
    inspect_time += 1
    if keys[pygame.K_e] and inspect == True and inspect_time >= 10  and main_menu == False:
        if SFX_music == True:
            close_sfx.play()
        inspect = False
        inspect_closed = True
        inspect_time = 0
        text_scroll = 0
    
    if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and inspect == False  and main_menu == False and game_launched == True:
        walking = True
        if pl_txr_trn == 0:
            pl_txr_trn = 1
        pl_txr_trn += 0.1
        look = "left"
        if x_player >= 320:
            x_player -= 5
        if x_player < 320:
            walking_out = True
            x += 5
            if x >= 0 and x_player >= 0:
                x_player -= 5
    if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and (keys[pygame.K_d] or keys[pygame.K_RIGHT])  and game_launched == True:
        walking = 0
        pl_txr_trn = 0
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and inspect == False  and main_menu == False:
            if x_player < 320:
                x -= 5
        

    if x >= 0:
        x = 0

    if walking == True:
        if round(pl_txr_trn, 1) == int(pl_txr_trn) * 1.5:
            if player_is_outside == True:
                walk_sfx_ = random.choice(walk_sfx)
                walk_sfx_.set_volume(random.random())
                if SFX_music == True: walk_sfx_.play()
                particles.append(particle(x_player, 640, "grass", -10, 0))
            if player_is_outside == False:
                walkwood_sfx_ = random.choice(walkwood_sfx)
                walkwood_sfx_.set_volume(random.uniform(0.5, 1.0))
                if SFX_music == True: walkwood_sfx_.play()
                particles.append(particle(x_player, 640, "wood", -5, 0))
        
        if int(pl_txr_trn) > 3:
            pl_txr_trn = 0.1
    
    if (x * -1 + x_player) >= 1300 and player_is_outside == True:
        player_is_outside = False
        

    elif (x * -1 + x_player) <= 1280 and player_is_outside == False:
        player_is_outside = True
    
    
    esc_but_time += 1


    if keys[pygame.K_ESCAPE] and esc_but_time >= 20  and game_launched == True:
        esc_but_time = 0
        if SFX_music == True: open_sfx.play()
        if main_menu == False:
            main_menu = True
            lang_select_set = False
        elif main_menu == True:
            main_menu = False
            lang_select_set = False




    if music_in == False and player_is_outside == False:
        music_in = True
        pygame.mixer.music.load("assets/music/simulation2.mp3")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
        if music == True:      
            pygame.mixer.music.play(-1)
        elif music == False: 
            pygame.mixer.music.stop()
    elif music_in == True and player_is_outside == True:
        music_in = False
        pygame.mixer.music.load("assets/music/simulation1.mp3")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
        if music == True:      
            pygame.mixer.music.play(-1)
        elif music == False: 
            pygame.mixer.music.stop()
    
        
    
    screen.blit(background_outside, (0,0))

    if player_is_outside == False:
        screen.blit(inside_bg,(1280 + x, 0))
        screen.blit(inside_bg,(2880 + x, 0))
        screen.blit(inside_bg,(4480 + x, 0))
        screen.blit(inside_bg,(6080 + x, 0))
        screen.blit(inside_bg,(7680 + x, 0))

        for i in range(len(frms)):
            
                    
            if x_player >= frms[i].x + x + 1280 - 110 and x_player <= frms[i].x + x + 1280 + 160 + 50:
                pygame.draw.rect(screen, (255, 255, 255), (frms[i].x + x + 1275, 295, 202, 250))
                
                if current_frame == i and pl_intsou == False:
                    pl_intsou = True
                    if SFX_music == True: inter_sfx.play()
                    
                elif current_frame != i:
                    pl_intsou = False

                current_frame = i
#Player press "E" to interact with the i number of frame.
                if keys[pygame.K_e] and inspect == False and inspect_closed == True  and inspect_time >= 10   and main_menu == False:
                    if SFX_music == True: open_sfx.play()
                    inspect = True
                    inspect_frame = i
                    inspect_time = 0
                    scrolled = 0

            
                    
                
            frms[i].draw_frame()
    if player_is_outside == True:
        for i in range(len(cloud)):
            cloud[i].draw()
        screen.blit(tree_png, (x + 50,-150))
        
        if random.randint(1, 200) <= 2:
            
            leafs.append(leaf(random.randint(1, 670), random.randint(100, 250), 0, "left"))
            
        if len(leafs) >= 0:
            for i in range(len(leafs)):
                leafs[i].y += random.randint(1,5)
                leafs[i].x += random.randint(1,2)
                if leafs[i].rotation <= 90 and leafs[i].turn == "left":
                    leafs[i].rotation += 1

                if leafs[i].rotation >= 90:
                    leafs[i].turn = "right"

                if leafs[i].turn == "right":
                    leafs[i].rotation -= 1

                if leafs[i].rotation <= 0:
                    leafs[i].turn = "left"


                screen.blit(pygame.transform.rotate(leaf_png, leafs[i].rotation), (leafs[i].x + x, leafs[i].y))
                if leafs[i].y >= 700:
                    leafs_to_remove.append(i)
            try:
                for i in range(len(leafs_to_remove)):
                    leafs.pop(leafs_to_remove[i])
            except:
                pass
            leafs_to_remove = []
    screen.blit(floor, (x,0))
    
    if look == "left":
        screen.blit(pygame.transform.scale_by(pl_txr[int(pl_txr_trn)], 5), (x_player,580))
    if look == "right":
        screen.blit(pygame.transform.scale_by(pygame.transform.flip(pl_txr[int(pl_txr_trn)], True, False), 5), (x_player,580))

    for i in range(len(npcs)):
        npcs[i].draw()
        

    if player_is_outside == True:
        screen.blit(museum_txr, (x + 1280, 80))
    if player_is_outside == False:
        leafs.clear()
        leafs_to_remove.clear()

    for i in range(len(particles)):
        particles[i].draw()
        particles[i].y += particles[i].velocity
        particles[i].velocity += 1
        if look == "left":
            particles[i].x += 1
            if walking_out == True:
                particles[i].x += 5
        else: 
            particles[i].x -= 1
            if walking_out == True:
                particles[i].x -= 5

        if particles[i].y >= 650:
            particles[i].velocity = (particles[i].velocity * -1) / 2
            particles[i].bounces += 1
        if particles[i].bounces >= 3:
           particles_to_remove.append(i)
    for i in range(len(particles_to_remove)):
        particles.pop(particles_to_remove[i])
    particles_to_remove = []    

    if player_is_outside == False:
            pygame.draw.rect(screen, (0, 0, 0), (0, 0, x + 1280, 720))
            pygame.draw.rect(screen, (0, 0, 0), (8320 + x, 0, 1280, 720))
    if player_is_outside == False:
        screen.blit(hud,(0,0))

    if x_player >= frms[current_frame].x + x + 1280 - 110 and x_player <= frms[current_frame].x + x + 1280 + 160 + 50:
        screen.blit(press_e,(880,670))

    

    
    if inspect == True:
        text_scroll += text_scroll_velocity
        if text_scroll_velocity >= 1:
            text_scroll_velocity -= 1
        if text_scroll_velocity <= -1:
            text_scroll_velocity += 1
        screen.blit(faded_Black, (0,0))
        frame_txr_inspect = frame_txr.convert_alpha()
        frame_txr_inspect.set_alpha(255 - space_key_down * 6)
        screen.blit(pygame.transform.scale_by(frame_txr_inspect, 5), (85,160))
        if current_frame + 1 <= len(picture_frame):
            try:
                macedonian_text_frame[current_frame] = pygame.transform.scale_by(macedonian_text_frame[current_frame], 790 / macedonian_text_frame[current_frame].get_width())
                english_text_frame[current_frame] = pygame.transform.scale_by(english_text_frame[current_frame], 790 / english_text_frame[current_frame].get_width())
            except:
                pass
            if lang == "mkd":
                try:
                    if current_frame != 7:
                        screen.blit(macedonian_text_frame[current_frame], (490,150 + text_scroll))
                    if current_frame == 7  and space_key_down > 0  and 1 / (space_key_down / 20) <= 0.9:
                        screen.blit(pygame.transform.scale_by(macedonian_text_frame[current_frame], 1 / (space_key_down / 20)), (490 + space_key_down * 9,150 - space_key_down * 2))
                    else:
                        screen.blit(macedonian_text_frame[current_frame], (490,150 + text_scroll))
                except:
                    pass
            else:
                try:
                    if current_frame != 7:
                        screen.blit(english_text_frame[current_frame], (490,150 + text_scroll))
                    if current_frame == 7 and space_key_down > 0 and 1 / (space_key_down / 20) <= 0.9:
                        screen.blit(pygame.transform.scale_by(english_text_frame[current_frame], 1 / (space_key_down / 20)), (490  + space_key_down * 9,150 - space_key_down * 2))
                    else:
                        screen.blit(english_text_frame[current_frame], (490,150 + text_scroll))
                except: pass


            if current_frame != 7:
                screen.blit(pygame.transform.scale(picture_frame[current_frame], (270, 350)), (25 + 85, 25 + 160))
            elif current_frame == 7:
                for i in range(len(frame7)):
                    if keys[pygame.K_SPACE]:
                        if space_key_down >= 50 and i != 2 and i != 3:
                            
                            screen.blit(pygame.transform.scale(picture_frame[current_frame][i], (270, 350)), (25 + 85 + i * space_key_down * 3, 25 + 160))
                        if space_key_down >= 50 and i == 2 or i == 3:
                            space_key_down1 += 1
                            if space_key_down1 >= 50:
                                space_key_down1 = 50
                            faded_Black.fill((0, 0, 0, 190 - space_key_down * 2))
                            for j in range(len(frame7_parts)):
                                if i == 2:
                                    if j == 0:
                                        
                                        screen.blit(pygame.transform.scale(frame7_parts[j], (270, 350)), (25 + 85 + i * space_key_down * 3, 25 + 160 + 3 * space_key_down1))
                                    if j == 1:
                                        screen.blit(pygame.transform.scale(frame7_parts[j], (270, 350)), (25 + 85 + i * space_key_down * 3, 25 + 160 + 3 * space_key_down1 *  -1))
                                if i == 3:
                                    if j == 2:
                                        screen.blit(pygame.transform.scale(frame7_parts[j], (270, 350)), (25 + 85 + i * space_key_down * 3, 25 + 160 + 2 * space_key_down1))
                                    if j == 3:
                                        screen.blit(pygame.transform.scale(frame7_parts[j], (270, 350)), (25 + 85 + i * space_key_down * 3, 25 + 160 + 3 * space_key_down1))
                                    if j == 4:
                                        screen.blit(pygame.transform.scale(frame7_parts[j], (270, 350)), (25 + 85 + i * space_key_down * 3, 25 + 160 + 2 * space_key_down1))
                                    if j == 5:
                                        screen.blit(pygame.transform.scale(frame7_parts[j], (270, 350)), (25 + 85 + i * space_key_down * 3, 25 + 160 + 3 * space_key_down1 * -1))
                        
                        elif space_key_down < 50:

                            screen.blit(pygame.transform.scale(picture_frame[current_frame][i], (270, 350)), (25 + 85 + i * space_key_down * 3, 25 + 160))
                        space_key_down += 1
                        if space_key_down >= 50:
                            #screen.blit(pygame.transform.scale(picture_frame[current_frame][i], (270, 350)), (25 + 85 + i, 25 + 160))
                            space_key_down = 50

                    else:
                        screen.blit(pygame.transform.scale(picture_frame[current_frame][i], (270, 350)), (25 + 85, 25 + 160))
                        screen.blit(press_space, (10,10))
                        space_key_down = 0
                        space_key_down1 = 0
                        faded_Black.fill((0, 0, 0, 190))
        #screen.blit(scroll_leader, (1240,200))
        #screen.blit(scroll_button, (1240,200))
        if event.type == pygame.MOUSEWHEEL and main_menu == False:
            text_scroll_velocity += event.y * 7
            if text_scroll_velocity > 20:
                text_scroll_velocity = 20
            elif text_scroll_velocity < -20:
                text_scroll_velocity = -20
            event.y = 0
        if 150 + text_scroll > 150:
            text_scroll = 0
            text_scroll_velocity = 0

    mouse_x, mouse_y = pygame.mouse.get_pos()
    mouse_buttons = pygame.mouse.get_pressed() 
    mouse_click_delay += 1
    if main_menu == True and settings_menu == False:
        screen.blit(faded_Black, (0,0))
        screen.blit(menu_play, (512,264))
        screen.blit(menu_settings, (512,338))
        screen.blit(menu_quit, (512,412))
        
        if mouse_x >= 512 and mouse_x <= 768:
            if mouse_y >= 264 and mouse_y <= 328:
                screen.blit(faded_black_button, (512,264))
                if mouse_buttons[0]:
                    main_menu = False
                    if SFX_music == True: click_sfx.play()
            if mouse_y >= 338 and mouse_y <= 402:
                screen.blit(faded_black_button, (512,338))
                if mouse_buttons[0]:
                    settings_menu = True
                    if SFX_music == True: click_sfx.play()
            if mouse_y >= 412 and mouse_y <= 476:
                screen.blit(faded_black_button, (512,412))
                if mouse_buttons[0]:
                    run = False
                    if SFX_music == True: click_sfx.play()
    
        pygame.mixer.music.set_volume(0.2)
    
    elif main_menu == True and settings_menu == True:
        screen.blit(faded_Black, (0,0))
        screen.blit(settings_lang, (512,264))
        screen.blit(controls_png, (20,20))
        if music == True: 
            screen.blit(pygame.transform.scale_by(Music_png[0], 3),(974, 264))
        else: screen.blit(pygame.transform.scale_by(Music_png[1], 3),(974, 264))

        if mouse_x >= 974 and mouse_x <= 1070 and mouse_y >= 264 and mouse_y <= 360:
            screen.blit(pygame.transform.scale(faded_black_button, (96, 96)), (974,264))
            if mouse_buttons[0] and mouse_click_delay >= 20:
                mouse_click_delay = 0
                if music == True:
                    music = False
                    pygame.mixer.music.stop()
                elif music == False:
                    music = True
                    pygame.mixer.music.play(-1)
        
        if SFX_music == True: screen.blit(pygame.transform.scale_by(SFX_png[0], 3),(868, 264))
        else: screen.blit(pygame.transform.scale_by(SFX_png[1], 3),(868, 264))

        if mouse_x >= 868 and mouse_x <= 964  and mouse_y >= 264 and mouse_y <= 360:
            screen.blit(pygame.transform.scale(faded_black_button, (96, 96)), (868,264))
            if mouse_buttons[0] and mouse_click_delay >= 20:
                mouse_click_delay = 0
                if SFX_music == True:
                    SFX_music = False
                elif SFX_music == False:
                    SFX_music = True
                    




        if mouse_x >= 512 and mouse_x <= 768:
            if mouse_y >= 264 and mouse_y <= 328:
                screen.blit(faded_black_button, (512,264))
                if mouse_buttons[0] and lang_select_set == False and mouse_click_delay >= 20:
                    lang_select_set = True
                    mouse_click_delay = 0
                    if SFX_music == True: click_sfx.play()
                elif mouse_buttons[0] and lang_select_set == True and mouse_click_delay >= 20:
                    lang_select_set = False
                    mouse_click_delay = 0
                    if SFX_music == True: click_sfx.play()
        else:
            lang_select_set = False

        if lang_select_set == True:
            screen.blit(settings_lang_eng, (512,328))
            screen.blit(settings_lang_mkd, (512,392))
            if mouse_x >= 512 and mouse_x <= 768:
                if mouse_y >= 328 and mouse_y <= 392:
                    screen.blit(faded_black_button, (512,328))
                    if mouse_buttons[0]  and mouse_click_delay >= 20:
                        lang = "eng"
                        if SFX_music == True: click_sfx.play()
                        mouse_click_delay = 0
                if mouse_y >= 392 and mouse_y <= 456:
                    screen.blit(faded_black_button, (512,392))
                    if mouse_buttons[0]  and mouse_click_delay >= 20:
                        lang = "mkd"
                        if SFX_music == True: click_sfx.play()
                        mouse_click_delay = 0


    elif main_menu == False:
        settings_menu = False
        pygame.mixer.music.set_volume(0.5)
                

    if main_menu1 == True:
        screen.blit(faded_Black,(0,0))
        screen.blit(start_button, (512,338))
        screen.blit(pygame.transform.scale_by(simulation_logo, 0.4), (215,10))
        screen.blit(pygame.transform.scale_by(controls_png, 0.7), (20,580))
        if music == True: 
                    screen.blit(pygame.transform.scale_by(Music_png[0], 3),(1164, 20))
        else: screen.blit(pygame.transform.scale_by(Music_png[1], 3),(1164, 20))
        
        if mouse_x >= 1164 and mouse_x <= 1260 and mouse_y >= 20 and mouse_y <= 116:
                    screen.blit(pygame.transform.scale(faded_black_button, (96, 96)), (1164,20))
                    if mouse_buttons[0] and mouse_click_delay >= 20:
                        mouse_click_delay = 0
                        if music == True:
                            music = False
                            pygame.mixer.music.stop()
                        elif music == False:
                            music = True
                            pygame.mixer.music.play(-1)

        if SFX_music == True: screen.blit(pygame.transform.scale_by(SFX_png[0], 3),(1048, 20))
        else: screen.blit(pygame.transform.scale_by(SFX_png[1], 3),(1048, 20))
        if mouse_x >= 1048 and mouse_x <= 1144  and mouse_y >= 20 and mouse_y <= 116:
                    screen.blit(pygame.transform.scale(faded_black_button, (96, 96)), (1048,20))
                    if mouse_buttons[0] and mouse_click_delay >= 20:
                        mouse_click_delay = 0
                        if SFX_music == True:
                            SFX_music = False
                        elif SFX_music == False:
                            SFX_music = True
        if mouse_y >= 338 and mouse_y <= 402 and mouse_x >= 512 and mouse_x <= 768 and main_menu1 == True:
            screen.blit(faded_black_button, (512,338))
            if mouse_buttons[0]:
                main_menu1 = False
                if SFX_music == True: click_sfx.play()
    pygame.display.flip()
    clock.tick(60)

    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()








