import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("⚽ Soccer Penalty Shootout")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

ball = pygame.Rect(280, 300, 20, 20)
goal = pygame.Rect(200, 50, 200, 20)
keeper = pygame.Rect(280, 70, 40, 20)
score = 0
shooting = False
vel = [0, 0]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and not shooting:
            if event.key == pygame.K_SPACE:
                shooting = True
                vel = [random.randint(-3, 3), -10]

    if shooting:
        ball.x += vel[0]
        ball.y += vel[1]
        vel[1] += 1
        keeper.x += random.choice([-5, 5])
        keeper.x = max(200, min(keeper.x, 360))
        if ball.colliderect(goal) and not ball.colliderect(keeper):
            score += 1
            ball.x, ball.y = 280, 300
            shooting = False
        if ball.y > 400:
            ball.x, ball.y = 280, 300
            shooting = False

    screen.fill((0, 128, 0))
    pygame.draw.rect(screen, (255, 255, 255), goal)
    pygame.draw.rect(screen, (0, 0, 255), keeper)
    pygame.draw.ellipse(screen, (255, 255, 0), ball)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    pygame.display.flip()
    clock.tick(30)
