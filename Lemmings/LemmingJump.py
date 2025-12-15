import pygame.image
from Lemmings.LemmingParent import LemmingParent
from Map import Map


# Ce lemming se transformera en coussin lorsqu'il tombe de plus de 2 blocs
class LemmingJump(LemmingParent):
    nom = "Coussin"

    def __init__(self, posX: int, posY: int):
        super().__init__(posX, posY)

        self.sprite = pygame.image.load("Sprites/lemmingJump.png")
        self.sprite = pygame.transform.scale(self.sprite, (32, 32))

    def move(self):
        # if the pillow lemming falls onto a standable surface after a 2+ blocks fall, create a pillow
        if self.nbFallenBlocks >= 2 and self.blockBelow() in self.standableBlocks and self.blockType() != "pillow":
            self.mapRenderer.setTileType(self.posX, self.posY, "pillow")

            fall = pygame.mixer.Sound("Musique/fall_damage_sound_effect.mp3")
            fall.set_volume(0.9)
            self.createSprite("deadJump"), fall.play()

            self.isAlive = False

        super().move()
