import pygame
WIDTH=600 
HEIGHT=600
TITLE="Rocket and Space"
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)
rocket=pygame.image.load("Rocket.png")
space=pygame.image.load("Spacebg.png")
rocketx=260
rockety=260
run=True
while run==True:
    screen.blit(space,(0,0))
    screen.blit(rocket,(rocketx,rockety))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_w:
                rockety=rockety-10
            if event.key==pygame.K_a:
                rocketx=rocketx-10
            if event.key==pygame.K_d:
                rocketx=rocketx+10
            if event.key==pygame.K_s:
                rockety=rockety+10
            
    pygame.display.update()
    
