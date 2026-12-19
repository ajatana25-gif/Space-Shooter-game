#Boilerplate for making your own pygame projects
import pygame

pygame.init()
pygame.mixer.init()

WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Name of game")
clock = pygame.time.Clock()
running = True

while running:
    dt = clock.tick(60)/1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
           running = False

pygame.quit()
