import pygame

from Map import Map
from PygameState import *
from Lemmings.LemmingParent import LemmingParent
from Lemmings.LemmingBridge import LemmingBridge
from Lemmings.LemmingLadder import LemmingLadder
from Lemmings.LemmingJump import LemmingJump



class Singleton(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]


class LemmingControl(metaclass=Singleton):
    def __init__(self):
        self.lemmingList = list()
        self.pygameState = PygameState()

    def update(self):
        self.move_all()
        self.checkWinCondition()

    def move_all(self):
        for lemming in self.lemmingList:
            lemming.move()
        for i in range(len(self.lemmingList) - 1, -1, -1):
            if not self.lemmingList[i].isAlive:
                self.lemmingList.pop(i)

    def render_all(self, offsetX: int):
        for lemming in self.lemmingList:
            sprite = lemming.sprite
            if lemming.direction == -1:
                sprite = pygame.transform.flip(sprite, True, False)

            self.pygameState.screen.blit(sprite, (offsetX + lemming.posX * 32 + lemming.offset_x, lemming.posY * 32 + lemming.offset_y))

    def add_lemming(self, lemming: LemmingParent):
        self.lemmingList.append(lemming)

    def checkWinCondition(self):
        for lemming in self.lemmingList:
            if lemming.blockType() == "end":
                youhou = pygame.mixer.Sound("Musique/winning_sound_effect_1.mp3")
                youhou.set_volume(0.5)
                youhou.play()
                self.lemmingList = []
                self.pygameState.spriteObjets = []

                Map.Map().nextLevel()