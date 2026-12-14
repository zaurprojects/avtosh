import pygame

WIDTH = 400
HEIGHT = 500
HORIZON = 200

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Avtosh")
clock = pygame.time.Clock()

x = 180
y = 400
running = True
while running:
    # INPUT
    for event in pygame.event.get():
        keys = pygame.key.get_pressed()
        if event.type == pygame.QUIT:
            running = False

    # UPDATE
    if keys[pygame.K_LEFT]:
        x -= 4
    if keys[pygame.K_RIGHT]:
        x += 4
    x = max(0, min(x, WIDTH - 40))

    # DRAW
    screen.fill((30, 90, 200))
    pygame.draw.rect(screen, (60, 140, 70), (0, HORIZON, WIDTH, HEIGHT - HORIZON))
    pygame.draw.rect(screen, (20, 60, 200), (x, y, 40, 40))
    pygame.draw.polygon(screen, (100, 100, 10), [
        (40, HEIGHT),
        (WIDTH - 40, HEIGHT),
        (WIDTH // 2 + 6, HORIZON),
        (WIDTH // 2 - 6, HORIZON),
    ])
    pygame.draw.polygon(screen, (240, 240, 240), [
        (WIDTH // 2 - 3, HEIGHT),
        (WIDTH // 2 + 3, HEIGHT),
        (WIDTH // 2, HORIZON),
    ])
    pygame.display.flip()
    clock.tick(60)

pygame.quit()