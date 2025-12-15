import pygame.image
from Lemmings.LemmingParent import LemmingParent
from Map import Map


# Ce lemming se transformera en pont lorsqu'il rencontre un trou
class LemmingBridge(LemmingParent):
    nom = "Pont"

    def __init__(self, posX: int, posY: int):
        super().__init__(posX, posY)
        self.sprite = pygame.image.load("Sprites/lemmingBridge.png")
        self.sprite = pygame.transform.scale(self.sprite, (32,32))

    def move(self):
        # conditions for building a bridge
        if self.blockFront() in self.phaseableBlocks and self.blockBelowFront() in self.phaseableBlocks and self.blockBelowFrontFront() == "solid":
            if self.blockBelow() not in self.phaseableBlocks:
                self.mapRenderer.setTileType(self.posX + 1, self.posY + 1, "platform")

                wood = pygame.mixer.Sound("Musique/wood_sound_effect.mp3")
                wood.set_volume(1.0)
                self.createSprite("platform", 1, 1), wood.play()

                # Dies right after creating the platform
                self.isAlive = False
                return

        super().move()

    def blockBelowFrontFront(self):
        return self.blockType(self.direction * 2, 1)
