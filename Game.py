import pygame
from MenuIngame import *
from Map.Map import Map
from PygameState import *
from Lemmings.LemmingControl import LemmingControl
from Lemmings.LemmingParent import LemmingParent
from Lemmings.LemmingLadder import LemmingLadder
from Map.Clouds import Clouds

class Game:
    def __init__(self, difficultyLevel: int):
        self.pygameState = PygameState()
        self.pygameState.running = True
        self.mapRenderer = Map()
        self.mapRenderer.loadLevel(difficultyLevel)
        PygameState.mapRenderer = self.mapRenderer

        self.menuInGame = MenuIngame()

        self.lemmingControl = LemmingControl()

        pygame.mixer.music.load("Musique/musique.mp3")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(loops=-1)
        self.clouds = Clouds()

    def run(self):
        while self.pygameState.running:
            # poll for events
            # pygame.QUIT event means the user clicked X to close your window
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.pygameState.running = False

            # fill the screen with a color to wipe away anything from last frame
            self.pygameState.screen.fill("#84fff2")

            self.menuInGame.update()

            # RENDER YOUR GAME HERE

            self.clouds.render()

            self.mapRenderer.renderMap(size=32, offset=256)

            for sprite in self.pygameState.spriteObjets:

                self.pygameState.screen.blit(sprite["sprite"], (sprite["x"], sprite["y"]))

            self.lemmingControl.render_all(offsetX=256)

            self.lemmingControl.update()

            self.menuInGame.draw()



            # flip() the display to put your work on screen
            pygame.display.flip()

            self.pygameState.clock.tick(60)  # limits FPS to 60

        pygame.quit()
