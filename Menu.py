import pygame
import pygame_menu
from Game import *

class Menu:
    def __init__(self):
        pygame.init()
        surface = pygame.display.set_mode((600, 400))
        pygame.display.set_caption('Jisatsu')
        gameIcon = pygame.image.load('Game.ico')
        pygame.display.set_icon(gameIcon)
        pygame.mixer.music.load("Musique/intro.ogg")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(loops=0)
        theme = pygame_menu.themes.THEME_DARK.copy()
        pygame.font.init()
        titleFont = pygame.font.Font("fonts/DeterminationMono.ttf", 60)
        widgetFont = pygame.font.Font("fonts/DeterminationMono.ttf", 40)
        theme.title_font_antialias = False
        theme.title_font_shadow = False
        theme.title_font = titleFont
        theme.widget_font = widgetFont

        self.menu = pygame_menu.Menu('Jisatsu', 600, 400, theme=theme)

        self.menu.add.selector('Niveau : ',
                               [('1', 1), ('2', 2), ('3', 3), ('4', 4), ('5', 5)],
                               selector_id="diff")
        self.menu.add.button('Jouer', self.start_the_game)
        self.menu.add.button('Quitter', pygame_menu.events.EXIT)

        self.menu.mainloop(surface)

    def start_the_game(self):
        level = self.menu.get_widget("diff").get_value()[0][1]

        game = Game(level)
        game.run()
        pass
