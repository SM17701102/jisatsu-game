import pygame

import PygameState


class Button:
    previousMouseState = False

    def __init__(self, pos_x: int, pos_y: int, size_x: int, size_y: int, label: str, callback, genericCallbackArg, defaultColor = "white"):
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.size_x = size_x
        self.size_y = size_y
        self.rect = pygame.rect.Rect(pos_x, pos_y, size_x, size_y)

        self.label = label

        self.defaultColor = defaultColor

        self.callback = callback
        self.callbackArg = genericCallbackArg

        self.pygameState = PygameState.PygameState()

    def draw(self, font: pygame.font.Font, disable: bool = False):
        if disable:
            pygame.draw.rect(self.pygameState.screen, (80,80,80), (self.pos_x, self.pos_y, self.size_x, self.size_y))
        else:
            pygame.draw.rect(self.pygameState.screen, self.defaultColor, (self.pos_x, self.pos_y, self.size_x, self.size_y))

        pygame.draw.rect(self.pygameState.screen, "black", (self.pos_x, self.pos_y, self.size_x, self.size_y), 2)

        textSurface = font.render(self.label, False, "black")
        self.pygameState.screen.blit(textSurface, (self.pos_x + 10, self.pos_y, self.size_x, self.size_y))

    def update(self, disabled: bool = False):
        if disabled:
            return

        if self.previousMouseState and pygame.mouse.get_pressed()[0] == False:
            x, y = pygame.mouse.get_pos()

            if self.rect.collidepoint(x, y):
                self.callback(self.callbackArg)

        self.previousMouseState = pygame.mouse.get_pressed()[0]
