import pygame, sys

pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Tank Battle 🛡️")
clock = pygame.time.Clock()

tank = pygame.Rect(250, 250, 40, 40)
bullets = []
enemy = pygame.Rect(100, 100, 40, 40)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(), sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bullets.append(pygame.Rect(tank.centerx, tank.top, 5, 10))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: tank.x -= 5
    if keys[pygame.K_RIGHT]: tank.x += 5
    if keys[pygame.K_UP]: tank.y -= 5
    if keys[pygame.K_DOWN]: tank.y += 5

    for b in bullets[:]:
        b.y -= 7
        if b.colliderect(enemy):
            print("Enemy destroyed!")
            bullets.remove(b)
            enemy.x, enemy.y = 400, 400
        if b.y < 0: bullets.remove(b)

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (0, 255, 0), tank)
    pygame.draw.rect(screen, (255, 0, 0), enemy)
    for b in bullets: pygame.draw.rect(screen, (255, 255, 0), b)

    pygame.display.flip()
    clock.tick(30)
