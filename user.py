import pygame
from animation import Animation


class User:
    def __init__(self, key_pull: dict, rect: tuple, speed: float, img_path: str = ""):
        self.anim = Animation(self)
        self.is_visible = False
        self.rect = pygame.Rect(rect)
        self.key_pull = key_pull
        self.speed = speed
        self.img_rect = self.rect.copy()
        self.status = "stay"
        self.gravitation = 10
        self.on_ground = True
        if img_path:
            self.is_image = True
            img = pygame.image.load(img_path).convert_alpha()
            self.user_img = pygame.transform.scale(img, (self.rect.width, self.rect.height))
        else:
            self.is_image = False
            self.base_user_color = "#000000"

        self.jump_force = 33

    status_list = ["run_r", "run_l", "jump", "roll", "stay", "fall", "on_box"]

    def draw(self, scene: pygame.Surface):
        """Draw character"""
        if self.is_image:
            scene.blit(self.user_img, self.img_rect)
        else:
            pygame.draw.rect(scene, self.base_user_color, self.img_rect)

    def debug_draw_rect(self, scene: pygame.Surface):
        pygame.draw.rect(scene, "red", self.rect, width=5)

    def animation_parameters(self):
        """Change animation parameters related to movement"""
        ...

    def run_right(self):
        self.rect.x += self.speed
        self.img_rect.x  += self.speed

    def run_left(self):
        self.rect.x -= self.speed
        self.img_rect.x -= self.speed

    def align(self):
        self.img_rect.center = self.rect.center

    def jump(self):
        if self.jump_force == 33:
            self.speed *= 2.5
        if self.jump_force > 0:
            self.on_ground = False
            self.change_rects_center((self.rect.centerx, self.rect.centery - (self.jump_force - 17)*0.9))
            self.jump_force -= 1
        else:
            self.status = "stay"
            self.jump_force = 33
            self.speed /= 2.5

    def roll(self):
        ...

    def change_rects_center(self, center):
        self.rect.center = center
        self.img_rect.center = center

    def moving(self, keys):
        if keys[self.key_pull["right"]]:
            self.run_right()
        elif keys[self.key_pull["left"]]:
            self.run_left()

        if keys[self.key_pull["up"]] and self.on_ground:
            self.status = "jump"
        elif keys[self.key_pull["down"]]:
            self.roll()

    def wall_stop(self, wall_list):
        for w in wall_list:
            if w.rect.collidepoint(self.rect.bottomleft) and w.rect.collidepoint(self.rect.bottomright):
                self.rect.bottom = w.rect.top
                self.on_ground = True
            elif w.rect.collidepoint(self.rect.topleft) and w.rect.collidepoint(self.rect.topright):
                self.rect.top = w.rect.bottom
            elif w.rect.collidepoint(self.rect.topright) and w.rect.collidepoint(self.rect.bottomright):
                self.rect.right = w.rect.left
            elif w.rect.collidepoint(self.rect.topleft) and w.rect.collidepoint(self.rect.bottomleft):
                self.rect.left = w.rect.right

    def fall_down(self, wall_list):
        flag = True
        for w in wall_list:
            if w.rect.collidepoint(self.rect.bottomleft) or w.rect.collidepoint(
                    self.rect.bottomright):
                flag = False
        if flag:
            self.status = "fall"
            self.on_ground = False
            self.rect.y += self.gravitation

    def logic(self, scene, keys, wall_list):
        if self.is_visible:
            self.align()
            self.draw(scene)
            self.moving(keys)
            if self.status in ("stay", "fall"):
                self.fall_down(wall_list)
            self.wall_stop(wall_list)

            if self.status == "jump":
                self.jump()

    def door_in_animation(self):
        ...
