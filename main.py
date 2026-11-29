#TO DO: Saturday - Code basic game loop , add NPCs (code npcs), add Land, add moveable camera for land (x-offset)
import pygame
pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("simulation")
clock = pygame.time.Clock()

background_outside = pygame.image.load("assets/land/bg.png").convert_alpha()
background_outside = pygame.transform.scale(background_outside, (1280, 720))

floor = pygame.image.load("assets/land/floor.png")
floor = pygame.transform.scale_by(floor, 5)

pl_test = pygame.image.load("assets/player/default0.png").convert_alpha()
pl_test = pygame.transform.scale_by(pl_test, 5)

pl_txr = [pygame.image.load("assets/player/default0.png").convert_alpha() , 
            pygame.image.load("assets/player/default1.png").convert_alpha() ,
            pygame.image.load("assets/player/default0.png").convert_alpha() ,
            pygame.image.load("assets/player/default2.png").convert_alpha()]





walking = False
look = "right"
x_player = 560
x = 0
player_is_outside = True

pl_txr_trn = 0



run = True
while run:
    screen.fill((0, 0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    
    if walking == False:
        pl_txr_trn = 0
        
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        walking = True
        pl_txr_trn += 0.1
        look = "right"
        if x_player <= 960:
            x_player += 5
        if x_player > 960:
            x -= 5
    

    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        walking = True
        pl_txr_trn += 0.1
        look = "left"
        if x_player >= 320:
            x_player -= 5
        if x_player < 320:
            x += 5
            if x >= 0 and x_player >= 0:
                x_player -= 5
    

    if x >= 0:
        x = 0

    if walking == True:
        if int(pl_txr_trn) > 3:
            pl_txr_trn = 0
    
    if player_is_outside == True:
        screen.blit(background_outside, (0,0))
    
    screen.blit(floor, (x,0))
    
    if look == "left":
        screen.blit(pygame.transform.scale_by(pl_txr[int(pl_txr_trn)], 5), (x_player,580))
    if look == "right":
        screen.blit(pygame.transform.scale_by(pygame.transform.flip(pl_txr[int(pl_txr_trn)], True, False), 5), (x_player,580))
        




    pygame.display.flip()
    clock.tick(60)

    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()








