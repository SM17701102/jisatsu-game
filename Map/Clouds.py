import random
from PygameState import *
class Clouds:
    def __init__(self):
        self.cloudList = []
        self.pygameState = PygameState()
        self.generateClouds(10)

    def generateClouds(self, number: int):
        for _ in range(number):
            height = self.pygameState.screen.get_height()
            width = self.pygameState.screen.get_width()
            self.cloudList.append([random.randint(0, width), random.randint(0, height/2), random.randint(50,200), pygame.transform.scale_by(pygame.image.load("Sprites/cloud.png"), 4)])

    def render(self):
        # Update cloud
        for cloud in self.cloudList:
            cloud[0] += 1
            if cloud[0] > self.pygameState.screen.get_width():
                cloud[0] = -256
        # Blit
        for cloud in self.cloudList:
            image = cloud[3]
            image.set_alpha(cloud[2])
            self.pygameState.screen.blit(image, (cloud[0], cloud[1]))