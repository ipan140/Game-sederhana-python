import pygame, random, sys
pygame.init()
W,H=800,300
scr=pygame.display.set_mode((W,H)); pygame.display.set_caption("Dino Runner")
clock=pygame.time.Clock(); font=pygame.font.SysFont(None,36)

GROUND=240
dino=pygame.Rect(80,GROUND-40,40,40)
vel_y=0; gravity=1.0; on_ground=True
cacti=[]; spawn_timer=0; score=0; speed=6

def spawn():
    h=random.choice([40,50,60]); w=random.choice([20,30,35])
    cacti.append(pygame.Rect(W,GROUND-h,w,h))

while True:
    dt=clock.tick(60)
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_SPACE and on_ground:
                vel_y=-16

    # physics
    vel_y+=gravity
    dino.y+=vel_y
    if dino.bottom>=GROUND:
        dino.bottom=GROUND; vel_y=0; on_ground=True
    else:
        on_ground=False

    # spawn cactus
    spawn_timer+=dt
    if spawn_timer>random.randint(900,1400):
        spawn(); spawn_timer=0

    # move cacti
    for c in cacti: c.x-=speed
    cacti=[c for c in cacti if c.right>0]

    # collision
    for c in cacti:
        if dino.colliderect(c):
            pygame.time.delay(600); pygame.quit(); sys.exit()

    # score & speed up
    score+=dt*0.01
    if int(score)%50==0: speed=6+int(score)//50

    # draw
    scr.fill((235,235,235))
    pygame.draw.line(scr,(120,120,120),(0,GROUND),(W,GROUND),3)
    pygame.draw.rect(scr,(60,60,60),dino,border_radius=6)
    for c in cacti:
        pygame.draw.rect(scr,(34,139,34),c,border_radius=4)
    scr.blit(font.render(f"Score: {int(score)}",True,(60,60,60)),(10,10))
    pygame.display.flip()
