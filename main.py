import pygame
import random

pygame.init()

screen=pygame.display.set_mode((800,550))

pygame.display.set_caption("pixel cursor")

running=True

positions=[]

while running:
    for event in pygame.event.get():
        if  event.type==pygame.QUIT:
            running=False

    screen.fill((15,15,15))

    mouse_x,mouse_y=pygame.mouse.get_pos()

    color=(random.randint(0,255),random.randint(0,255),random.randint(0,255))

   
    

    positions.append((mouse_x,mouse_y,color))

    if len(positions)>400:
        positions.pop(0)

    for i in range(len(positions)):
        pos=positions[i]

       

        size=int((i+1)/len(positions)*15)
        fade=int((i+1)/len(positions)*255)

        color=pos[2]
        faded_color=(
            int(color[0]*fade/255),
            int(color[1]*fade/255),
            int(color[2]*fade/255)
            )

        pygame.draw.rect(screen,faded_color,(pos[0],pos[1],size,size))


    pygame.display.update()

pygame.quit()