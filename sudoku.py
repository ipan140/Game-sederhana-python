import pygame, sys

pygame.init()
SIZE = 60
GRID = 9
WIDTH = SIZE * GRID
HEIGHT = SIZE * GRID
FONT = pygame.font.SysFont("Arial", 32)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku")

grid = [[0]*GRID for _ in range(GRID)]
selected = None

def draw():
    screen.fill((255,255,255))
    for r in range(GRID):
        for c in range(GRID):
            rect = pygame.Rect(c*SIZE, r*SIZE, SIZE, SIZE)
            pygame.draw.rect(screen, (200,200,200), rect, 1)
            if grid[r][c]:
                txt = FONT.render(str(grid[r][c]), True, (0,0,0))
                screen.blit(txt, (c*SIZE+20, r*SIZE+15))
    # bold line
    for i in range(0, GRID+1):
        lw = 3 if i%3==0 else 1
        pygame.draw.line(screen, (0,0,0), (0,i*SIZE),(WIDTH,i*SIZE), lw)
        pygame.draw.line(screen, (0,0,0), (i*SIZE,0),(i*SIZE,HEIGHT), lw)
    if selected:
        r,c = selected
        pygame.draw.rect(screen,(255,0,0),(c*SIZE, r*SIZE, SIZE, SIZE),3)
    pygame.display.update()

while True:
    draw()
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            x,y = e.pos
            selected = (y//SIZE, x//SIZE)
        if e.type == pygame.KEYDOWN and selected:
            r,c = selected
            if e.key == pygame.K_0 or e.key == pygame.K_BACKSPACE: grid[r][c]=0
            elif pygame.K_1 <= e.key <= pygame.K_9: grid[r][c] = e.key - pygame.K_0
