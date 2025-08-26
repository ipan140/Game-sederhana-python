import pygame, sys

pygame.init()
ROWS, COLS = 6, 7
SIZE = 100
WIDTH, HEIGHT = COLS*SIZE, (ROWS+1)*SIZE
RADIUS = SIZE//2 - 5

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Connect Four")
FONT = pygame.font.SysFont("Arial", 40)

board = [[0]*COLS for _ in range(ROWS)]
turn = 1

def draw():
    screen.fill((0,0,255))
    for r in range(ROWS):
        for c in range(COLS):
            color = (0,0,0)
            if board[r][c]==1: color=(255,0,0)
            elif board[r][c]==2: color=(255,255,0)
            pygame.draw.circle(screen,color,(c*SIZE+SIZE//2,(r+1)*SIZE+SIZE//2),RADIUS)
    pygame.display.update()

def drop(col):
    for r in range(ROWS-1,-1,-1):
        if board[r][col]==0:
            board[r][col]=turn
            return True
    return False

while True:
    draw()
    for e in pygame.event.get():
        if e.type==pygame.QUIT: pygame.quit(); sys.exit()
        if e.type==pygame.MOUSEBUTTONDOWN:
            col = e.pos[0]//SIZE
            if drop(col):
                turn = 3-turn
