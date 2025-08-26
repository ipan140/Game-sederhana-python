import pygame
import random
import sys

# Inisialisasi
pygame.init()

# Ukuran layar
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone")

# Warna
WHITE = (255, 255, 255)
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)

# Clock
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 32)

# Burung
bird = pygame.Rect(100, HEIGHT//2, 30, 30)
gravity = 0.5
bird_movement = 0

# Pipa
pipe_width = 60
pipe_gap = 150
pipes = []
SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, 1500)

# Skor
score = 0

def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, pipe)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bird_movement = -8
        if event.type == SPAWNPIPE:
            pipe_height = random.randint(100, 400)
            top_pipe = pygame.Rect(WIDTH, 0, pipe_width, pipe_height)
            bottom_pipe = pygame.Rect(WIDTH, pipe_height + pipe_gap, pipe_width, HEIGHT)
            pipes.append(top_pipe)
            pipes.append(bottom_pipe)

    # Update burung
    bird_movement += gravity
    bird.y += bird_movement

    # Gerakkan pipa
    pipes = [p.move(-5, 0) for p in pipes if p.x > -pipe_width]

    # Cek tabrakan
    for p in pipes:
        if bird.colliderect(p) or bird.y >= HEIGHT:
            pygame.quit()
            sys.exit()

    # Skor
    for p in pipes:
        if p.x == bird.x:
            score += 0.5  # dua pipa (atas dan bawah)

    # Gambar
    screen.fill(BLUE)
    pygame.draw.rect(screen, (255, 255, 0), bird)
    draw_pipes(pipes)
    score_text = font.render(f"Score: {int(score)}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)
