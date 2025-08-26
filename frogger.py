# frogger.py
import pygame, sys, random
pygame.init()
W,H=600,600
scr=pygame.display.set_mode((W,H)); pygame.display.set_caption("Frogger (simple)")
clock=pygame.time.Clock()

frog=pygame.Rect(W//2-15,H-60,30,30)
lanes=[(H-120, 3, 4), (H-200, 4, -5), (H-280, 5, 3)]  # y, count, speed
cars=[]
for y,count,speed in lanes:
    for i in range(count):
        x = random.randrange(0,W)
        cars.append(pygame.Rect(x,y,60,30))
car_speeds = [speed for _,_,speed in lanes for _ in range( (lambda c: c)(1) )] 

# simpler handle speeds by mapping lanes
lane_speeds = {lanes[i][0]:lanes[i][2] for i in range(len(lanes))}

def reset_frog():
    frog.x=W//2-15; frog.y=H-60

while True:
    dt=clock.tick(60)
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_UP: frog.y-=80
            if e.key==pygame.K_DOWN: frog.y+=80
            if e.key==pygame.K_LEFT and frog.left>0: frog.x-=80
            if e.key==pygame.K_RIGHT and frog.right<W: frog.x+=80

    # move cars
    for c in cars:
        c.x += lane_speeds[c.y]
        if c.right < 0: c.x = W+random.randint(0,200)
        if c.left > W: c.x = -random.randint(0,200)

    # collision
    for c in cars:
        if frog.colliderect(c):
            pygame.time.delay(300); reset_frog()

    # win
    if frog.top <= 40:
        pygame.time.delay(300); reset_frog()

    scr.fill((80,180,255))
    pygame.draw.rect(scr,(30,160,40),(0,0,W,40))
    pygame.draw.rect(scr,(50,200,100),frog)
    for c in cars: pygame.draw.rect(scr,(200,40,40),c)
    pygame.display.flip()
