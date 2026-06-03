import pygame


class Box:
    def __init__(self, rect: tuple, img_path: str):
        self.rect = pygame.Rect(rect)
        self.speed = 0
        self.gravitation = 10

        x, y, w, h = self.rect
        self.up_rect = pygame.Rect(x + w * 0.1, y, w * 0.8, h * 0.1)
        self.down_rect = pygame.Rect(x + w * 0.1, y + h * 0.9, w * 0.8, h * 0.1)
        self.left_rect = pygame.Rect(x, y + h * 0.1, w * 0.1, h * 0.8)
        self.right_rect = pygame.Rect(x + w * 0.9, y + h * 0.1, w * 0.1, h * 0.8)

        if img_path:
            self.is_image = True
            img = pygame.image.load(img_path).convert_alpha()
            self.box_img = pygame.transform.scale(img, (self.rect.width, self.rect.height))
        else:
            self.is_image = False
            self.base_box_color = "#520067"

    def draw_box(self, scene: pygame.Surface):
        if self.is_image:
            scene.blit(self.box_img, self.rect)
        else:
            pygame.draw.rect(scene, self.base_box_color, self.rect)

        self.debug(scene)

    def debug(self, scene):
        pygame.draw.rect(scene, "red", self.up_rect)
        pygame.draw.rect(scene, "green", self.down_rect)
        pygame.draw.rect(scene, "blue", self.left_rect)
        pygame.draw.rect(scene, "black", self.right_rect)

    def align(self):
        x, y, w, h = self.rect
        self.up_rect = pygame.Rect(x + w * 0.1, y, w * 0.8, h * 0.1)
        self.down_rect = pygame.Rect(x + w * 0.1, y + h * 0.9, w * 0.8, h * 0.1)
        self.left_rect = pygame.Rect(x, y + h * 0.1, w * 0.1, h * 0.8)
        self.right_rect = pygame.Rect(x + w * 0.9, y + h * 0.1, w * 0.1, h * 0.8)

    def fall_down(self, wall_list):
        flag = True
        for w in wall_list:
            if w.rect.collidepoint(self.rect.bottomleft) or w.rect.collidepoint(
                    self.rect.bottomright):
                flag = False
        if flag:
            self.rect.y += self.gravitation

    def passive_moving(self, user_list):
        for u in user_list:
            if u.rect.colliderect(self.up_rect):
                u.rect.bottom = self.rect.top
                u.on_ground = True
            elif u.rect.colliderect(self.left_rect):
                self.rect.left = u.rect.right
            elif u.rect.colliderect(self.right_rect):
                self.rect.right = u.rect.left

        self.align()

    def logic(self, user_list, wall_list):
        self.passive_moving(user_list)
        self.fall_down(wall_list)
