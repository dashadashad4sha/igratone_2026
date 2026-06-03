import pygame


class Door:
    def __init__(self, rect: tuple, door_img_path: str = "", door_type: str = "in"):
        self.rect = pygame.Rect(rect)
        self.type = door_type
        if door_img_path:
            self.is_image = True
            img = pygame.image.load(door_img_path).convert_alpha()
            self.door_img = pygame.transform.scale(img, (self.rect.width, self.rect.height))
        else:
            self.is_image = False
            self.base_door_color = "#fafafa"

        self.gap_x = 30
        self.gap_y = 10
        self.status = "inactive"

    def draw_door(self, scene: pygame.Surface):
        if self.is_image:
            scene.blit(self.door_img, self.rect)
        else:
            pygame.draw.rect(scene, self.base_door_color, self.rect)

    def door_in(self, user_list: tuple):
        for u in user_list:
            print("here")
            u.change_rects_center((self.rect.centerx + self.gap_x, self.rect.centery + self.gap_y))
            u.is_visible = True
            # door_in_animation

        self.door_open()

    def door_out(self, user):
        user.is_visible = False
        self.door_open()

    def logic(self, keys, user_list):
        if self.type == "in" and self.status == "inactive":
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.door_in(user_list)
                self.status = "active"

        if self.type == "out" and self.status == "active":
            for u in user_list:
                if u.rect.collidepoint(self.rect.center):
                    self.door_out(u)

    def _314door(self):
        ...

    def door_open(self):
        ...

    def debug(self, keys):
        if keys[pygame.K_o] and self.type == "out":
            self.status = "active"
