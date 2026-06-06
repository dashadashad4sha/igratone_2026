import pygame
from scene import Scene
from user import User

pygame.init()

clock = pygame.time.Clock()
pygame.display.set_caption("ИГРАТОН 2026")
HEIGHT = 700
WIDTH = 1400
is_running = True


def button_func_text():
    print("dfskjhdfskjdfs")



screen = pygame.display.set_mode((WIDTH, HEIGHT))
# scene_object = Scene(screen, ((300, 500, 500, 40), (200, 100, 100, 500), (100, 650, 1200, 20)),
#                      doors=(((300, 400, 50, 100), "", "in"), ((750, 400, 50, 100), "", "out")),
#                      boxes=(((500, 450, 50, 50), ""),), stairs=((500, 100, 60, 400),),
#                      buttons=(((600, 480, 50, 20), button_func_text, ""),),
#                      blackboards=(((1200, 600, 50, 50), (1200, 20, 200, 200)),))

scene_object = Scene(screen, (
    (-100, 500, 250, 20), (-100, 500, 250, 20), (600, 540, 100, 100), (1250, 520, 250, 20), (875, 440, 250, 20),
    (-100, 360, 850, 20), (-100, 260, 200, 100), (225, 165, 1275, 20), (-100, 640, 1600, 60)),
                     doors=(((10, 540, 50, 100), "", "in"),
                            ((15, 410, 40, 90), "", "in"),
                            ((1300, 65, 50, 100), "", "out"),
                            ((1200, 75, 40, 90), "", "out")),
                     obstacles=(((300, 185, 40, 175),), ((300, 0, 40, 165),),),
                     buttons=(((400, 340, 100, 20),  ""),
                              ((400, 145, 100, 20),  "")),
                     )


def invisible_obstacles():
    global scene_object
    for o in scene_object.obstacle_objects:
        o.is_visible = False


def visible_obstacles():
    global scene_object
    for o in scene_object.obstacle_objects:
        o.is_visible = True


for b in scene_object.button_objects:
    b.function = invisible_obstacles
    b.unfunction = visible_obstacles


weierstrass = User(
    {"up": pygame.K_w, "down": pygame.K_s,
     "left": pygame.K_a, "right": pygame.K_d},
    (0, 0, 40, 80), 3)

kovalevskaya = User(
    {"up": pygame.K_UP, "down": pygame.K_DOWN,
     "left": pygame.K_LEFT, "right": pygame.K_RIGHT},
    (0, 0, 40, 80), 4)

weierstrass.base_user_color = "#58dcff"
kovalevskaya.base_user_color = "#ff85b8"
user_list = [weierstrass, kovalevskaya]

while is_running:
    scene_object.draw()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            is_running = False
    keys = pygame.key.get_pressed()
    for u in user_list:
        u.logic(screen, keys, scene_object)

    scene_object.logic(keys, user_list)

    clock.tick(80)
    pygame.display.flip()
