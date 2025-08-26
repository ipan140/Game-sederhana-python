import pygame
import random
import sys

# Inisialisasi
pygame.init()

# Ukuran layar
WIDTH, HEIGHT = 400, 400
GRID = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Warna
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
WHITE = (255, 255, 255)

# Snake
snake = [(100, 100)]
snake_dir = (GRID, 0)

# Food
food = (200, 200)

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

def draw_snake(snake):
    for x, y in snake:
        pygame.draw.rect(screen, GREEN, (x, y, GRID, GRID))

def draw_food(food):
    pygame.draw.rect(screen, RED, (food[0], food[1], GRID, GRID))

score = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake_dir != (0, GRID):
                snake_dir = (0, -GRID)
            if event.key == pygame.K_DOWN and snake_dir != (0, -GRID):
                snake_dir = (0, GRID)
            if event.key == pygame.K_LEFT and snake_dir != (GRID, 0):
                snake_dir = (-GRID, 0)
            if event.key == pygame.K_RIGHT and snake_dir != (-GRID, 0):
                snake_dir = (GRID, 0)

    # Update snake
    new_head = (snake[0][0] + snake_dir[0], snake[0][1] + snake_dir[1])
    snake.insert(0, new_head)

    # Makan makanan
    if snake[0] == food:
        score += 1
        food = (random.randrange(0, WIDTH, GRID), random.randrange(0, HEIGHT, GRID))
    else:
        snake.pop()

    # Cek tabrakan
    if (snake[0][0] < 0 or snake[0][0] >= WIDTH or
        snake[0][1] < 0 or snake[0][1] >= HEIGHT or
        len(snake) != len(set(snake))):
        pygame.quit()
        sys.exit()

    # Gambar
    screen.fill(BLACK)
    draw_snake(snake)
    draw_food(food)
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(10)
