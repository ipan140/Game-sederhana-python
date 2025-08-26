import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((500, 600))
pygame.display.set_caption("🏀 Basketball Free Throw")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

ball = pygame.Rect(240, 500, 20, 20)
hoop = pygame.Rect(200, 100, 100, 10)
score = 0
shooting = False
velocity = [0, 0]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and not shooting:
            if event.key == pygame.K_SPACE:
                shooting = True
                velocity = [random.randint(-3, 3), -10]

    if shooting:
        ball.x += velocity[0]
        ball.y += velocity[1]
        velocity[1] += 1
        if ball.colliderect(hoop):
            score += 1
            ball.x, ball.y = 240, 500
            shooting = False
        if ball.y > 600:
            ball.x, ball.y = 240, 500
            shooting = False

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (200, 0, 0), hoop)
    pygame.draw.ellipse(screen, (255, 165, 0), ball)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    pygame.display.flip()
    clock.tick(30)
