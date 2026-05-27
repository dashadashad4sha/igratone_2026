from animation import Animation


class User:
    def __init__(self, key_pull):
        self.anim = Animation(self)

    def draw(self, surface):
        """Draw character"""
        ...

    def animation_parameters(self):
        """Change animation parameters related to movement"""
        ...

    def moving(self, keys):
        """Change rectangle properties"""
        ...
