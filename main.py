import pygame

pygame.init()
screen = pygame.display.set_mode((400,500))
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
    x = max(0, min(x,360))

    # DRAW
    screen.fill((30, 90, 200))
    pygame.draw.rect(screen, (20, 60, 200), (x, y, 40, 40))
    pygame.display.flip()

    clock.tick(60)

pygame.quit()