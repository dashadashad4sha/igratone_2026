import pygame
from wall import Wall
from button import Button
from puddle import Puddle
from achievement import Achievement
from box import Box
from door import Door


class Scene:
    def __init__(self, scene: pygame.Surface, walls: tuple, buttons: tuple = (),
                 boxes: tuple = (),
                 puddles: tuple = (), doors: tuple = (), achievements: tuple = ()) -> None:
        self.wall_objects = [Wall(w) for w in walls]
        self.button_objects = [Button() for b in buttons]
        self.puddle_objects = [Puddle() for p in puddles]
        self.box_objects = [Box(*b) for b in boxes]
        self.door_objects = [Door(*d) for d in doors]
        self.achievement_objects = [Achievement() for a in achievements]
        self.surface = scene

    def draw(self) -> None:
        """For every frame call"""
        background_color = "#526769"
        self.surface.fill(background_color)
        for w in self.wall_objects: w.draw_wall(self.surface)
        for d in self.door_objects: d.draw_door(self.surface)
        for b in self.box_objects: b.draw_box(self.surface)

    def logic(self, keys, user_list, wall_list):
        for d in self.door_objects:
            d.logic(keys, user_list)
            d.debug(keys)
        for b in self.box_objects:
            b.logic(user_list, wall_list)
