import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("🎣 Fishing Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

hook = pygame.Rect(240, 0, 20, 20)
fish = pygame.Rect(random.randint(0, 480), 400, 20, 20)
score = 0
fall = 5
caught = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        hook.x -= 5
    if keys[pygame.K_RIGHT]:
        hook.x += 5

    hook.y += fall
    if hook.y > 500:
        hook.y = 0
        hook.x = 240
        caught = False

    if hook.colliderect(fish) and not caught:
        score += 1
        caught = True
        fish.x = random.randint(0, 480)
        fish.y = 400

    screen.fill((0, 100, 200))
    pygame.draw.rect(screen, (139, 69, 19), hook)
    pygame.draw.ellipse(screen, (255, 100, 0), fish)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    pygame.display.flip()
    clock.tick(30)
