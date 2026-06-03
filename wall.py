import pygame


class Wall:
    def __init__(self, rect: tuple, wall_img_path: str = ""):
        camera_coef = 0
        self.rect = pygame.Rect(rect)

        x, y, w, h = self.rect
        g = 3
        self.up_rect = pygame.Rect(x + g, y, w - 2 * g, g)
        self.down_rect = pygame.Rect(x + g, y + h - g, w - 2 * g, g)
        self.left_rect = pygame.Rect(x, y + g, g, h - 2 * g)
        self.right_rect = pygame.Rect(x + w  - g, y + g, g, h - 2 * g)
        if wall_img_path:
            self.is_image = True
            img = pygame.image.load(wall_img_path).convert_alpha()
            self.wall_img = pygame.transform.scale(img, (self.rect.width, self.rect.height))
        else:
            self.is_image = False
            self.base_wall_color = "#676767"

    def debug(self, scene):
        pygame.draw.rect(scene, "blue", self.up_rect)
        pygame.draw.rect(scene, "blue", self.down_rect)
        pygame.draw.rect(scene, "blue", self.left_rect)
        pygame.draw.rect(scene, "blue", self.right_rect)

    def draw_wall(self, scene: pygame.Surface):
        if self.is_image:
            scene.blit(self.wall_img, self.rect)
        else:
            pygame.draw.rect(scene, self.base_wall_color, self.rect)
            self.debug(scene)
