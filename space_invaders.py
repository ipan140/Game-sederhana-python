# space_invaders.py
import pygame, sys, random
pygame.init()
W,H=600,700
scr=pygame.display.set_mode((W,H)); pygame.display.set_caption("Space Invaders (simple)")
clock=pygame.time.Clock(); font=pygame.font.SysFont(None,28)

# player
player=pygame.Rect(W//2-20,H-60,40,30)
player_speed=6
bullets=[]
bullet_speed= -7

# aliens
aliens=[]
rows,cols=4,8
alien_w,alien_h=40,30
for r in range(rows):
    for c in range(cols):
        x=60+c*(alien_w+10)
        y=50+r*(alien_h+10)
        aliens.append(pygame.Rect(x,y,alien_w,alien_h))
alien_dir=1
alien_speed = 20  # px per move
move_timer=0

score=0

def reset():
    pass

while True:
    dt=clock.tick(60)
    move_timer+=dt
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_SPACE:
                bullets.append(pygame.Rect(player.centerx-3,player.top-10,6,10))

    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left>0: player.x-=player_speed
    if keys[pygame.K_RIGHT] and player.right<W: player.x+=player_speed

    # bullets
    for b in bullets[:]:
        b.y += bullet_speed
        if b.bottom < 0: bullets.remove(b)
        else:
            for a in aliens[:]:
                if b.colliderect(a):
                    bullets.remove(b)
                    aliens.remove(a)
                    score+=10
                    break

    # alien movement (step move every 700ms)
    if move_timer>700:
        move_timer=0
        shift_down=False
        # detect boundary
        for a in aliens:
            if (a.right + alien_dir*10 >= W-10) or (a.left + alien_dir*10 <= 10):
                shift_down=True
                break
        if shift_down:
            for a in aliens:
                a.y += 20
            alien_dir *= -1
        else:
            for a in aliens:
                a.x += alien_dir * 10

    # aliens shoot randomly
    if random.random() < 0.02 and aliens:
        shooter=random.choice(aliens)
        bullets.append(pygame.Rect(shooter.centerx-3, shooter.bottom, 6, 10))
        bullet_speed = 6  # downward bullet when shot by alien (switch temporary)
    # reset bullet_speed for player bullets (simple hack)
    # collision: aliens reach player
    for a in aliens:
        if a.colliderect(player) or a.bottom>=H-60:
            pygame.time.delay(500); pygame.quit(); sys.exit()

    scr.fill((10,10,30))
    pygame.draw.rect(scr,(50,200,50),player)
    for a in aliens: pygame.draw.rect(scr,(200,50,50),a)
    for b in bullets: pygame.draw.rect(scr,(255,255,0),b)
    scr.blit(font.render(f"Score: {score}",True,(255,255,255)),(10,10))
    pygame.display.flip()
