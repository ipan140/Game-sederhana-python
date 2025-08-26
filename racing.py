import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((400, 600))
pygame.display.set_caption("🏎️ Racing 2D")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

car = pygame.Rect(180, 500, 40, 60)
obstacles = []
score = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car.x > 0:
        car.x -= 5
    if keys[pygame.K_RIGHT] and car.x < 360:
        car.x += 5

    if random.randint(1, 20) == 1:
        obstacles.append(pygame.Rect(random.randint(0, 360), -60, 40, 60))

    for obs in obstacles:
        obs.y += 5
        if obs.colliderect(car):
            print("💥 Game Over! Skor:", score)
            pygame.quit()
            sys.exit()
        if obs.y > 600:
            obstacles.remove(obs)
            score += 1

    screen.fill((50, 50, 50))
    pygame.draw.rect(screen, (0, 255, 0), car)
    for obs in obstacles:
        pygame.draw.rect(screen, (255, 0, 0), obs)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    pygame.display.flip()
    clock.tick(30)
