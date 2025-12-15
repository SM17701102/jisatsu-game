import pygame


class Singleton(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]


class PygameState(metaclass=Singleton):
    def __init__(self):
        pygame.init()
        self.spriteObjets = []
        self.screen = pygame.display.set_mode((1408, 512))
        self.clock = pygame.time.Clock()
        self.running = False
