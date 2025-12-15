from Button import Button
from Lemmings.LemmingControl import *
from PygameState import *
from Lemmings.LemmingParent import LemmingParent
from Lemmings.LemmingLadder import LemmingLadder
from Lemmings.LemmingJump import LemmingJump
from Lemmings.LemmingBridge import LemmingBridge
from Lemmings.LemmingDirection import LemmingDirection

class MenuIngame:
    lemmingTypes = [LemmingBridge, LemmingLadder, LemmingJump, LemmingDirection, LemmingParent]
    couleurs = [(31,169,89),(195,183,42),(198,48,194),(157,27,27),(75,136,185)]
    buttons = []

    def __init__(self):
        self.cooldown = 0
        self.cooldownTime = 15
        self.pygameState = PygameState()

        pygame.font.init()
        self.font = pygame.font.Font("fonts/DeterminationMono.ttf", 36)

        for i in range(len(self.lemmingTypes)):
            button = Button(20, 20 + (i*50), 200, 40, self.lemmingTypes[i].nom, self.buttonCallback, self.lemmingTypes[i], self.couleurs[i])
            self.buttons.append(button)

    def draw(self):
        disabled = False

        if self.cooldown != 0:
            disabled = True

        for button in self.buttons:
            button.draw(self.font, disabled)

    def update(self):
        disabled = False

        if self.cooldown != 0:
            disabled = True
            self.cooldown -= 1

        for button in self.buttons:
            button.update(disabled)

    def buttonCallback(self, lemmingType):
        x, y = PygameState.mapRenderer.getSpawnPoint()
        newLemming = lemmingType(x, y)

        lemmingControl = LemmingControl()
        lemmingControl.add_lemming(newLemming)

        self.cooldown = self.cooldownTime
