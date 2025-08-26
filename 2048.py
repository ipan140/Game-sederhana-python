# 2048.py
import pygame, sys, random

pygame.init()
SIZE = 100
GRID_LEN = 4
WIDTH = SIZE * GRID_LEN
HEIGHT = SIZE * GRID_LEN
FONT = pygame.font.SysFont("Arial", 36)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2048 Game")

grid = [[0] * GRID_LEN for _ in range(GRID_LEN)]

def new_tile():
    r, c = random.choice([(r, c) for r in range(4) for c in range(4) if grid[r][c] == 0])
    grid[r][c] = random.choice([2, 4])

def draw():
    screen.fill((187, 173, 160))
    for r in range(GRID_LEN):
        for c in range(GRID_LEN):
            val = grid[r][c]
            rect = pygame.Rect(c*SIZE, r*SIZE, SIZE, SIZE)
            pygame.draw.rect(screen, (205, 193, 180), rect, border_radius=8)
            if val:
                txt = FONT.render(str(val), True, (0,0,0))
                screen.blit(txt, (c*SIZE+30, r*SIZE+30))
    pygame.display.update()

def compress(row):
    new = [i for i in row if i != 0]
    new += [0]*(GRID_LEN-len(new))
    return new

def merge(row):
    for i in range(GRID_LEN-1):
        if row[i] != 0 and row[i] == row[i+1]:
            row[i] *= 2
            row[i+1] = 0
    return compress(row)

def move_left():
    global grid
    grid = [merge(compress(r)) for r in grid]

def move_right():
    global grid
    grid = [list(reversed(merge(compress(list(reversed(r)))))) for r in grid]

def move_up():
    global grid
    grid = list(map(list, zip(*grid)))
    move_left()
    grid = list(map(list, zip(*grid)))

def move_down():
    global grid
    grid = list(map(list, zip(*grid)))
    move_right()
    grid = list(map(list, zip(*grid)))

new_tile()
new_tile()

while True:
    draw()
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_LEFT: move_left(); new_tile()
            if e.key == pygame.K_RIGHT: move_right(); new_tile()
            if e.key == pygame.K_UP: move_up(); new_tile()
            if e.key == pygame.K_DOWN: move_down(); new_tile()
