#TO DO: Saturday - Code basic game loop , add NPCs (code npcs), add Land, add moveable camera for land (x-offset)
import pygame
pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("simulation")
clock = pygame.time.Clock()

background_outside = pygame.image.load("assets/land/bg.png").convert_alpha()
background_outside = pygame.transform.scale(background_outside, (1280, 720))

player_is_outside = True
run = True
while run:
    screen.fill((0, 0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    if player_is_outside == True:
        screen.blit(background_outside, (0,0))
    pygame.display.flip()
    clock.tick(60)


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()








