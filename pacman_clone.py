import pygame, sys

pygame.init()
screen = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Pac-Man Clone 👻")
clock = pygame.time.Clock()

pacman = pygame.Rect(200, 200, 20, 20)
food = [pygame.Rect(50, 50, 10, 10), pygame.Rect(300, 100, 10, 10)]
ghost = pygame.Rect(100, 300, 20, 20)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(), sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: pacman.x -= 5
    if keys[pygame.K_RIGHT]: pacman.x += 5
    if keys[pygame.K_UP]: pacman.y -= 5
    if keys[pygame.K_DOWN]: pacman.y += 5

    # makan food
    for f in food[:]:
        if pacman.colliderect(f):
            food.remove(f)

    # kena ghost
    if pacman.colliderect(ghost):
        print("Game Over!")
        pygame.quit(), sys.exit()

    screen.fill((0, 0, 0))
    pygame.draw.ellipse(screen, (255, 255, 0), pacman)
    for f in food: pygame.draw.rect(screen, (255, 255, 255), f)
    pygame.draw.rect(screen, (255, 0, 0), ghost)

    pygame.display.flip()
    clock.tick(30)
