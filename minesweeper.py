import pygame, sys, random

pygame.init()
ROWS, COLS = 10, 10
SIZE = 40
WIDTH, HEIGHT = COLS*SIZE, ROWS*SIZE
FONT = pygame.font.SysFont("Arial", 24)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Minesweeper")

mines = set(random.sample(range(ROWS*COLS), 15))
revealed = set()
flags = set()

def neighbors(r,c):
    for dr in (-1,0,1):
        for dc in (-1,0,1):
            if dr==0 and dc==0: continue
            nr, nc = r+dr, c+dc
            if 0<=nr<ROWS and 0<=nc<COLS: yield nr,nc

def count_mines(r,c):
    return sum((nr*COLS+nc) in mines for nr,nc in neighbors(r,c))

def flood(r,c):
    if (r,c) in revealed: return
    revealed.add((r,c))
    if count_mines(r,c)==0:
        for nr,nc in neighbors(r,c): flood(nr,nc)

def draw():
    screen.fill((180,180,180))
    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(c*SIZE,r*SIZE,SIZE,SIZE)
            if (r,c) in revealed:
                pygame.draw.rect(screen,(200,200,200),rect)
                if (r*COLS+c) in mines:
                    pygame.draw.circle(screen,(0,0,0),rect.center,10)
                else:
                    n = count_mines(r,c)
                    if n>0:
                        txt = FONT.render(str(n),True,(0,0,255))
                        screen.blit(txt,(c*SIZE+12,r*SIZE+8))
            else:
                pygame.draw.rect(screen,(100,100,100),rect)
                if (r,c) in flags:
                    pygame.draw.circle(screen,(255,0,0),rect.center,10)
            pygame.draw.rect(screen,(0,0,0),rect,1)
    pygame.display.update()

while True:
    draw()
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
        if e.type==pygame.MOUSEBUTTONDOWN:
            x,y = e.pos
            r,c = y//SIZE, x//SIZE
            if e.button==1: # left click
                if (r*COLS+c) in mines:
                    print("💣 Game Over!")
                    pygame.quit(); sys.exit()
                flood(r,c)
            elif e.button==3: # right click
                if (r,c) in flags: flags.remove((r,c))
                else: flags.add((r,c))
