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
    keypressed=pygame.key.get_pressed()
    if keypressed[pygame.K_UP]:
        rockety=rockety-2
    if keypressed[pygame.K_LEFT]:
        rocketx=rocketx-2
    if keypressed[pygame.K_RIGHT]:
        rocketx=rocketx+2
    if keypressed[pygame.K_DOWN]:
        rockety=rockety+2
    
    if rockety<0:
        rockety=0
    if rocketx<0:
        rocketx=0
    if rocketx>450:
        rocketx=450
    if rockety>381:
        rockety=381


    pygame.display.update()
    
