import pygame

pygame.init()
screen = pygame.display.set_mode((400,500))
pygame.display.set_caption("Avtosh")
clock = pygame.time.Clock()

running = True
while running:
    # INPUT
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # UPDATE

    # DRAW
    screen.fill((30, 90, 200))
    pygame.display.flip()

    clock.tick(60)

pygame.quit()