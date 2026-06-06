import pygame


class Blackboard:
    def __init__(self, rect: tuple, func, text: str, blackboard_img_path: str = ""):
        self.rect = pygame.Rect(rect)
        x, y, w, h = self.rect
        g = 3
        self.up_rect = pygame.Rect(x + g, y, w - 2 * g, g)
        self.function = func
        self.pressed_status = False
        self.was_pressed = False
        self.text = text

        if blackboard_img_path:
            self.is_image = True
            img = pygame.image.load(blackboard_img_path).convert_alpha()
            self.blackboard_img_path = pygame.transform.scale(img, (self.rect.width, self.rect.height))
        else:
            self.is_image = False
            self.blackboard_color = "#525367"

    def draw_text_table(self, scene: pygame.Surface):
        if self.is_image:
            scene.blit(self.blackboard_img_path, self.rect)
        else:
            pygame.draw.rect(scene, self.blackboard_color, self.rect)

    def show_table(self, scene: pygame.Surface):
        ...


