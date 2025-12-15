import pygame
from Lemmings.LemmingParent import LemmingParent
from Map import Map


# Ce lemming se transformera en échelle lorsqu'il rencontre un mur
class LemmingLadder(LemmingParent):
    nom = "Échelle"

    def __init__(self, posX: int, posY: int):
        super().__init__(posX, posY)
        self.sprite = pygame.image.load("Sprites/lemmingLadder.png")
        self.sprite = pygame.transform.scale(self.sprite, (32, 32))

    def move(self):
        # mettre != "air" à la place de == "sol" pour les blocks devant si nécessaire
        if self.blockFront() == "solid" and self.blockBelow() in self.standableBlocks \
                and self.blockType() != "ladder" and self.nbFallenBlocks < 2:
            while self.blockFront() == "solid":
                self.mapRenderer.setTileType(self.posX, self.posY, "ladder")

                wood = pygame.mixer.Sound("Musique/wood_sound_effect.mp3")
                wood.set_volume(1.0)
                self.createSprite("ladder"), wood.play()


                self.posY -= 1

            # après avoir créer l'échelle, le lemming meurt
            self.isAlive = False
            return

        super().move()
