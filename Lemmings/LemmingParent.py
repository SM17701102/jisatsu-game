import pygame
from Map.Map import Map
from PygameState import PygameState


# Lemming par défaut et classe parent des autres lemmings (Ladder, Bridge et Jump)
class LemmingParent:
    nom = "Neutre"
    standableBlocks = {"solid", "platform", "ladder"}
    phaseableBlocks = {"air", "start", "ladder", "end", "pillow", "direction"}

    def __init__(self, posX: int, posY: int):
        self.offset_x = 0
        self.offset_y = 0
        self.frameTime = 15
        self.frame = 0
        self.posX = posX
        self.posY = posY
        self.nbFallenBlocks = 0
        self.isAlive = True
        self.mapRenderer = Map()
        # direction droite
        self.direction = 1
        self.pygameState = PygameState()
        # TODO: sprite default
        self.sprite = pygame.image.load("Sprites/lemmingDefault.png")
        self.sprite = pygame.transform.scale(self.sprite, (32, 32))

    def move(self):
        # resets the number of fallen blocks
        if self.blockType() == "pillow":
            self.nbFallenBlocks = 0

        # If the block underneath is standable, and you fell onto it, call land behavior
        if self.blockBelow() in self.standableBlocks and self.nbFallenBlocks >= 2:
            self.isAlive = False
            return

        if self.blockBelow() in self.standableBlocks:
            self.nbFallenBlocks = 0

        if self.blockFront() == "direction":
            self.direction = -self.direction

        # animation
        if self.frame != self.frameTime:
            if self.blockBelow() not in self.standableBlocks:
                self.offset_y += 32/self.frameTime
                self.frame += 1
                return

            if self.blockFront() in self.phaseableBlocks:
                self.offset_x += (32/self.frameTime * self.direction)
                self.frame += 1
                return

            # If on a ladder, climb it
            if self.blockType() == "ladder":
                self.offset_y -= 32 / self.frameTime
                self.frame += 1
                return

        self.offset_x = 0
        self.offset_y = 0
        self.frame = 0

        # If block underneath is not standable, start falling
        if self.blockBelow() not in self.standableBlocks:
            self.posY += 1

            # Keeping track of how many blocks we fell through
            self.nbFallenBlocks += 1
            return

        # If block in front is phaseable, go through it
        if self.blockFront() in self.phaseableBlocks:
            self.posX += self.direction
            return

        # If on a ladder, climb it
        if self.blockType() == "ladder":
            self.posY -= 1
            return

    def createSprite(self, sprite: str, posX: int = 0, posY: int = 0):
        sprite = pygame.image.load("Map/tiles/"+sprite+".png")
        sprite = pygame.transform.scale(sprite, (32, 32))
        sprite.set_colorkey("black")

        pos_x = 256 + (self.posX + posX) * 32
        pos_y = (self.posY + posY) * 32

        temp = {"sprite": sprite, "x": pos_x, "y": pos_y}

        self.pygameState.spriteObjets.append(temp)

    def blockType(self, offsetX: int = 0, offSetY: int = 0):
        return self.mapRenderer.getTileType(self.posX + offsetX, self.posY + offSetY)

    def blockBelow(self):
        return self.blockType(0, 1)

    def blockBelowFront(self):
        return self.blockType(self.direction, 1)

    def blockFront(self):
        return self.blockType(self.direction, 0)

    def isInLadder(self):
        return self.blockType() == "ladder"

    def frontBelowIsClear(self):
        return self.blockBelowFront() == "air"
