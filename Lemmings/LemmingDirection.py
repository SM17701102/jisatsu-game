import pygame.image
from Lemmings.LemmingParent import LemmingParent
from Map import Map


# Ce lemming se transformera en pont lorsqu'il rencontre un trou
class LemmingDirection(LemmingParent):
    nom = "Direction"

    def __init__(self, posX: int, posY: int):
        super().__init__(posX, posY)
        self.sprite = pygame.image.load("Sprites/lemmingDirection.png")
        self.sprite = pygame.transform.scale(self.sprite, (32, 32))

    def move(self):
        # If the lemming is blocked and will not die of fall damage
        if self.blockFront() == "solid" and self.blockBelow() in self.standableBlocks \
                and self.blockType() != "ladder" and self.nbFallenBlocks < 2:
            self.mapRenderer.setTileType(self.posX, self.posY, "direction")

            if self.direction == 1:
                self.createSprite("directionLeft")
            else:
                self.createSprite("directionRight")

            # Dies right after creating the direction sign
            self.isAlive = False
            return

        super().move()


    def blockBelowFrontFront(self):
        return self.blockType(self.direction * 2, 1)
