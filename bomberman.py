# bomberman.py
import pygame, sys, time
pygame.init()
CELL=40
COLS,ROWS=13,11
W,H=COLS*CELL,ROWS*CELL
scr=pygame.display.set_mode((W,H)); pygame.display.set_caption("Bomberman (simple)")
clock=pygame.time.Clock()

# grid: 0 empty, 1 hard, 2 soft
grid=[[0]*COLS for _ in range(ROWS)]
for y in range(ROWS):
    for x in range(COLS):
        if x==0 or y==0 or x==COLS-1 or y==ROWS-1 or (x%2==0 and y%2==0):
            grid[y][x]=1
        elif (x>1 or y>1) and (x< COLS-2 or y<ROWS-2) and ( (x+y)%3==0):
            grid[y][x]=2

player=(1,1)
bombs=[]  # (x,y,placed_time)
explosion_time=1000

def place_bomb(px,py):
    if grid[py][px]==0:
        bombs.append((px,py,pygame.time.get_ticks()))

def apply_explosion(x,y):
    grid[y][x]=0
    for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
        nx,ny=x+dx,y+dy
        if 0<=nx<COLS and 0<=ny<ROWS:
            if grid[ny][nx]==2:
                grid[ny][nx]=0

while True:
    dt=clock.tick(30)
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
        if e.type==pygame.KEYDOWN:
            x,y=player
            if e.key==pygame.K_LEFT and x>0 and grid[y][x-1]==0: player=(x-1,y)
            if e.key==pygame.K_RIGHT and x<COLS-1 and grid[y][x+1]==0: player=(x+1,y)
            if e.key==pygame.K_UP and y>0 and grid[y-1][x]==0: player=(x,y-1)
            if e.key==pygame.K_DOWN and y<ROWS-1 and grid[y+1][x]==0: player=(x,y+1)
            if e.key==pygame.K_SPACE:
                place_bomb(player[0],player[1])

    # bombs handling
    now=pygame.time.get_ticks()
    for b in bombs[:]:
        if now - b[2] > explosion_time:
            apply_explosion(b[0],b[1])
            bombs.remove(b)

    scr.fill((20,20,20))
    for y in range(ROWS):
        for x in range(COLS):
            r=pygame.Rect(x*CELL,y*CELL,CELL,CELL)
            if grid[y][x]==1:
                pygame.draw.rect(scr,(120,120,120),r)
            elif grid[y][x]==2:
                pygame.draw.rect(scr,(180,120,80),r)
            else:
                pygame.draw.rect(scr,(30,30,60),r,1)
    # bombs
    for b in bombs:
        pygame.draw.circle(scr,(255,80,0),(b[0]*CELL+CELL//2,b[1]*CELL+CELL//2),CELL//3)
    # player
    pygame.draw.rect(scr,(50,200,50),(player[0]*CELL,player[1]*CELL,CELL,CELL))
    pygame.display.flip()
