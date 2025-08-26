import pygame, sys, random
pygame.init()
W,H=600,700
scr=pygame.display.set_mode((W,H)); pygame.display.set_caption("Breakout")
clock=pygame.time.Clock()

paddle=pygame.Rect(W//2-60,H-40,120,15)
ball=pygame.Rect(W//2-8,H//2,16,16)
vel=[4,-5]

# Buat blok
blocks=[]
rows,cols=6,10; bw,bh= W//cols-8,25
for r in range(rows):
    for c in range(cols):
        x=4+c*(bw+8); y=60+r*(bh+8)
        blocks.append(pygame.Rect(x,y,bw,bh))

while True:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left>0: paddle.x-=8
    if keys[pygame.K_RIGHT] and paddle.right<W: paddle.x+=8

    ball.x+=vel[0]; ball.y+=vel[1]
    if ball.left<=0 or ball.right>=W: vel[0]*=-1
    if ball.top<=0: vel[1]*=-1
    if ball.bottom>=H: pygame.time.delay(600); pygame.quit(); sys.exit()

    if ball.colliderect(paddle) and vel[1]>0:
        vel[1]*=-1
        # sudut pantulan berdasarkan posisi tabrakan
        offset=(ball.centerx-paddle.centerx)/ (paddle.width/2)
        vel[0]=int(6*offset)

    hit=None
    for b in blocks:
        if ball.colliderect(b):
            hit=b; break
    if hit:
        blocks.remove(hit)
        # tentukan arah pantulan
        if abs(ball.bottom-hit.top)<10 and vel[1]>0: vel[1]*=-1
        elif abs(ball.top-hit.bottom)<10 and vel[1]<0: vel[1]*=-1
        elif abs(ball.right-hit.left)<10 and vel[0]>0: vel[0]*=-1
        elif abs(ball.left-hit.right)<10 and vel[0]<0: vel[0]*=-1

    scr.fill((15,15,20))
    pygame.draw.rect(scr,(230,230,230),paddle, border_radius=8)
    pygame.draw.ellipse(scr,(250,250,250),ball)
    for i,b in enumerate(blocks):
        col=(50+30*(i%5), 100+20*((i//5)%5), 180)
        pygame.draw.rect(scr,col,b,border_radius=6)
    if not blocks:
        pygame.display.set_caption("Breakout - You Win!")
    pygame.display.flip(); clock.tick(60)
