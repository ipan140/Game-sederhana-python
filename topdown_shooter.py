import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Top-Down Shooter 🔫")
clock = pygame.time.Clock()

player = pygame.Rect(250, 400, 30, 30)
bullets = []
enemies = [pygame.Rect(random.randint(0, 470), 0, 30, 30) for _ in range(5)]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(), sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bullets.append(pygame.Rect(player.centerx, player.top, 5, 10))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: player.x -= 5
    if keys[pygame.K_RIGHT]: player.x += 5

    for b in bullets[:]:
        b.y -= 7
        if b.y < 0: bullets.remove(b)
        for e in enemies[:]:
            if b.colliderect(e):
                enemies.remove(e)
                bullets.remove(b)
                enemies.append(pygame.Rect(random.randint(0, 470), 0, 30, 30))
                break

    for e in enemies: e.y += 2
    for e in enemies:
        if e.colliderect(player):
            print("Game Over!")
            pygame.quit(), sys.exit()

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (0, 255, 0), player)
    for b in bullets: pygame.draw.rect(screen, (255, 255, 0), b)
    for e in enemies: pygame.draw.rect(screen, (255, 0, 0), e)

    pygame.display.flip()
    clock.tick(30)
