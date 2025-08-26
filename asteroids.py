# asteroids.py
import pygame, sys, random, math
pygame.init()
W,H=800,600
scr=pygame.display.set_mode((W,H)); pygame.display.set_caption("Asteroids (simple)")
clock=pygame.time.Clock()

# ship
ship=pygame.Vector2(W/2,H/2)
angle=0
vel=pygame.Vector2(0,0)
thrust=0.2
friction=0.99

# bullets
bullets=[]
B_SPEED=10

# asteroids
class Ast:
    def __init__(self,pos=None,size=3):
        self.pos = pygame.Vector2(pos if pos else (random.randrange(W), random.randrange(H)))
        self.size=size
        ang=random.random()*math.pi*2
        self.vel=pygame.Vector2(math.cos(ang), math.sin(ang)) * (2.0/(size))
    def draw(self,s):
        r=20*self.size
        pygame.draw.circle(s,(180,180,180), (int(self.pos.x),int(self.pos.y)), r,2)

asts=[Ast(size=random.choice([1,2,3])) for _ in range(5)]

def wrap(v):
    if v.x<0: v.x+=W
    if v.x>W: v.x-=W
    if v.y<0: v.y+=H
    if v.y>H: v.y-=H

while True:
    dt=clock.tick(60)
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
        if e.type==pygame.KEYDOWN and e.key==pygame.K_SPACE:
            dirv=pygame.Vector2(math.cos(angle), math.sin(angle))
            bullets.append([pygame.Vector2(ship), dirv*B_SPEED])

    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: angle -= 0.08
    if keys[pygame.K_RIGHT]: angle += 0.08
    if keys[pygame.K_UP]:
        vel += pygame.Vector2(math.cos(angle), math.sin(angle)) * thrust

    vel *= friction
    ship += vel
    wrap(ship)

    for b in bullets[:]:
        b[0] += b[1]
        if not (0<=b[0].x<=W and 0<=b[0].y<=H):
            bullets.remove(b)
        else:
            for a in asts[:]:
                if b[0].distance_to(a.pos) < 20*a.size:
                    try: bullets.remove(b)
                    except: pass
                    asts.remove(a)
                    if a.size>1:
                        asts.append(Ast(a.pos, a.size-1))
                        asts.append(Ast(a.pos, a.size-1))
                    break

    for a in asts:
        a.pos += a.vel
        wrap(a.pos)
        if ship.distance_to(a.pos) < 20*a.size:
            pygame.time.delay(400); pygame.quit(); sys.exit()

    scr.fill((0,0,0))
    # draw ship
    p1 = ship + pygame.Vector2(math.cos(angle), math.sin(angle))*12
    p2 = ship + pygame.Vector2(math.cos(angle+2.5), math.sin(angle+2.5))*12
    p3 = ship + pygame.Vector2(math.cos(angle-2.5), math.sin(angle-2.5))*12
    pygame.draw.polygon(scr,(200,200,255),[p1,p2,p3])
    for b in bullets:
        pygame.draw.circle(scr,(255,200,0),(int(b[0].x),int(b[0].y)),3)
    for a in asts: a.draw(scr)
    pygame.display.flip()