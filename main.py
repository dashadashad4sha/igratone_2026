import pygame
from scene import Scene
from user import User

pygame.init()

clock = pygame.time.Clock()
pygame.display.set_caption("ИГРАТОН 2026")
HEIGHT = 700
WIDTH = 1400
is_running = True

screen = pygame.display.set_mode((WIDTH, HEIGHT))
scene_object = Scene(screen, ((300, 500, 500, 40), (200, 100, 100, 500), (100, 650, 1200, 20)),
                     doors=(((300, 400, 50, 100), "", "in"), ((750, 400, 50, 100), "", "out")),
                     boxes=(((500, 450, 50, 50), ""), ))
weierstrass = User(
    {"up": pygame.K_w, "down": pygame.K_s,
     "left": pygame.K_a, "right": pygame.K_d},
    (0, 0, 40, 80), 2)

kovalevskaya = User(
    {"up": pygame.K_UP, "down": pygame.K_DOWN,
     "left": pygame.K_LEFT, "right": pygame.K_RIGHT},
    (0, 0, 40, 80), 2)

user_list = [weierstrass, kovalevskaya]

while is_running:
    scene_object.draw()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            is_running = False
    keys = pygame.key.get_pressed()
    for u in user_list:
        u.logic(screen, keys, scene_object.wall_objects)
        u.debug_draw_rect(screen)

    scene_object.logic(keys, user_list, scene_object.wall_objects)

    clock.tick(80)
    pygame.display.flip()
