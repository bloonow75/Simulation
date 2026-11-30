#TO DO: Saturday - Code basic game loop , add NPCs (code npcs), add Land, add moveable camera for land (x-offset)

#Bugs!! - Player is stuck in move stance when not moving



import pygame
import os, sys, subprocess
import random
venv_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".venv", "Scripts", "python.exe")
if os.path.exists(venv_py) and os.path.abspath(sys.executable) != os.path.abspath(venv_py):
    sys.exit(subprocess.call([venv_py, os.path.abspath(__file__)]))



pygame.init()



pygame.mixer.music.load("assets/music/simulation1.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)


walk_sfx = [pygame.mixer.Sound("assets/sfx/grass/walk1.wav"), pygame.mixer.Sound("assets/sfx/grass/walk2.wav"), pygame.mixer.Sound("assets/sfx/grass/walk3.wav")]
walkwood_sfx = [pygame.mixer.Sound("assets/sfx/wood/walkwood1.wav"), pygame.mixer.Sound("assets/sfx/wood/walkwood2.wav"), pygame.mixer.Sound("assets/sfx/wood/walkwood3.wav")]






screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("simulation")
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


walking = False
look = "right"
x_player = 560
x = 0
player_is_outside = True

pl_txr_trn = 0

frame_txr = pygame.image.load("assets/land/frame.png")

class frame:
    def __init__(self, order, x_times, y):
        self.order = order
        self.y = y
        self.x = self.order * x_times
        
    def draw_frame(self):
        self.frame_txr = pygame.transform.scale_by(frame_txr, 3)
        screen.blit(self.frame_txr, (self.x + x + 1280 ,self.y))

frms = []

for i in range(6):
    frms.append(frame(i + 1, 640, 300))







music_in = False

run = True
while run:
    screen.fill((0, 0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    
    if walking == False:
        pl_txr_trn = 0
    if not keys[pygame.K_a] or keys[pygame.K_LEFT] or not keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            walking = False   
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        walking = True
        if pl_txr_trn == 0:
            pl_txr_trn = 1
        pl_txr_trn += 0.1
        look = "right"
        if x_player <= 960:
            x_player += 5
        if x_player > 960:
            if not (keys[pygame.K_a] or keys[pygame.K_LEFT]) and (keys[pygame.K_d] or keys[pygame.K_RIGHT]):
                x -= 5
        
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        walking = True
        if pl_txr_trn == 0:
            pl_txr_trn = 1
        pl_txr_trn += 0.1
        look = "left"
        if x_player >= 320:
            x_player -= 5
        if x_player < 320:
            x += 5
            if x >= 0 and x_player >= 0:
                x_player -= 5
    if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and (keys[pygame.K_d] or keys[pygame.K_RIGHT]):
        walking = 0
        pl_txr_trn = 0
        

    if x >= 0:
        x = 0

    if walking == True:
        if round(pl_txr_trn, 1) == int(pl_txr_trn) * 1.5:
            if player_is_outside == True:
                walk_sfx_ = random.choice(walk_sfx)
                walk_sfx_.set_volume(random.random())
                walk_sfx_.play()
            if player_is_outside == False:
                walkwood_sfx_ = random.choice(walkwood_sfx)
                walkwood_sfx_.set_volume(random.uniform(0.5, 1.0))
                walkwood_sfx_.play()
        
        if int(pl_txr_trn) > 3:
            pl_txr_trn = 0.1
    
    if (x * -1 + x_player) >= 1300 and player_is_outside == True:
        player_is_outside = False
        

    elif (x * -1 + x_player) <= 1280 and player_is_outside == False:
        player_is_outside = True
        
        

    if music_in == False and player_is_outside == False:
        music_in = True
        pygame.mixer.music.load("assets/music/simulation2.mp3")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
    elif music_in == True and player_is_outside == True:
        music_in = False
        pygame.mixer.music.load("assets/music/simulation1.mp3")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
    
        
    
    screen.blit(background_outside, (0,0))

    if player_is_outside == False:
        screen.blit(inside_bg,(1280 + x, 0))
        screen.blit(inside_bg,(2880 + x, 0))
        screen.blit(inside_bg,(4480 + x, 0))
        screen.blit(inside_bg,(6080 + x, 0))
        screen.blit(inside_bg,(7680 + x, 0))

        for i in range(len(frms)):
            frms[i].draw_frame()

        


    screen.blit(floor, (x,0))
    
    if look == "left":
        screen.blit(pygame.transform.scale_by(pl_txr[int(pl_txr_trn)], 5), (x_player,580))
    if look == "right":
        screen.blit(pygame.transform.scale_by(pygame.transform.flip(pl_txr[int(pl_txr_trn)], True, False), 5), (x_player,580))

    if player_is_outside == True:
        screen.blit(museum_txr, (x + 1280, 80))
        

    if player_is_outside == False:
            pygame.draw.rect(screen, (0, 0, 0), (0, 0, x + 1280, 720))
            
    if player_is_outside == False:
        screen.blit(hud,(0,0))

    

    pygame.display.flip()
    clock.tick(60)

    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()








