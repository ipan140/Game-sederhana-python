import pygame, sys

pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Mario Clone 🍄")
clock = pygame.time.Clock()

player = pygame.Rect(100, 300, 40, 40)
gravity = 0
jumping = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(), sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    if keys[pygame.K_SPACE] and not jumping:
        gravity = -15
        jumping = True

    gravity += 1
    player.y += gravity
    if player.y >= 300:
        player.y = 300
        jumping = False

    screen.fill((135, 206, 235))
    pygame.draw.rect(screen, (255, 0, 0), player)
    pygame.draw.rect(screen, (0, 255, 0), (0, 340, 600, 60))
    pygame.display.flip()
    clock.tick(30)
