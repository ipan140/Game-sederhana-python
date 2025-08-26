import pygame, sys
pygame.init()
W,H=800,500
scr=pygame.display.set_mode((W,H)); pygame.display.set_caption("Pong")
clock=pygame.time.Clock(); font=pygame.font.SysFont(None,48)

p_w,p_h=12,100
p1=pygame.Rect(30,(H-p_h)//2,p_w,p_h)
p2=pygame.Rect(W-30-p_w,(H-p_h)//2,p_w,p_h)
ball=pygame.Rect(W//2-10,H//2-10,20,20)
bv=[5,-5]
s1=s2=0

def reset():
    ball.center=(W//2,H//2); bv[0]*=-1; bv[1]=(-5 if bv[1]>0 else 5)

while True:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
    keys=pygame.key.get_pressed()
    if keys[pygame.K_w] and p1.top>0: p1.y-=7
    if keys[pygame.K_s] and p1.bottom<H: p1.y+=7
    if keys[pygame.K_UP] and p2.top>0: p2.y-=7
    if keys[pygame.K_DOWN] and p2.bottom<H: p2.y+=7

    ball.x+=bv[0]; ball.y+=bv[1]
    if ball.top<=0 or ball.bottom>=H: bv[1]*=-1
    if ball.colliderect(p1) and bv[0]<0: bv[0]*=-1
    if ball.colliderect(p2) and bv[0]>0: bv[0]*=-1
    if ball.left<=0: s2+=1; reset()
    if ball.right>=W: s1+=1; reset()

    scr.fill((20,20,20))
    pygame.draw.rect(scr,(200,200,200),p1); pygame.draw.rect(scr,(200,200,200),p2)
    pygame.draw.ellipse(scr,(240,240,240),ball)
    pygame.draw.aaline(scr,(120,120,120),(W//2,0),(W//2,H))
    scr.blit(font.render(f"{s1}",True,(255,255,255)),(W//2-60,20))
    scr.blit(font.render(f"{s2}",True,(255,255,255)),(W//2+40,20))
    pygame.display.flip(); clock.tick(60)
