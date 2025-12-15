import pytmx
from PygameState import *
from Map.Clouds import Clouds

class Singleton(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]


class Map(metaclass=Singleton):

    def __init__(self):
        return

    def loadLevel(self, difficultyLevel: int):
        self.tmxdata = pytmx.load_pygame(f"Map/level_{difficultyLevel}.tmx")
        self.pygameState = PygameState()
        self.mapState = []
        self.convertMap()
        self.difficulty = difficultyLevel

    def nextLevel(self):
        if self.difficulty < 5:
            self.loadLevel(self.difficulty + 1)

    def convertMap(self):
        # Init map
        for _ in range(self.tmxdata.width):
            listIndex = []
            for _ in range(self.tmxdata.height):
                listIndex.append(("air", None))
            self.mapState.append(listIndex)

        for layer in self.tmxdata.visible_layers:
            for x, y, image in layer.tiles():
                if self.tmxdata.get_tile_properties(x, y, 0) is None:
                    continue

                image = pygame.transform.scale(image, (32,32))
                self.mapState[x][y] = (self.tmxdata.get_tile_properties(x, y, 0)["type"], image)

    def renderMap(self, size: int, offset: int):
        for x in range(len(self.mapState)):
            for y in range(len(self.mapState[x])):
                if self.mapState[x][y][1] is None:
                    continue

                self.pygameState.screen.blit(self.mapState[x][y][1], (offset + x * size, y * size))

    def getSpawnPoint(self):
        for x in range(len(self.mapState)):
            for y in range(len(self.mapState[x])):
                if self.mapState[x][y][0] == "start":
                    return tuple((x, y))
        return tuple((0, 0))

    def getTileType(self, x: int, y: int):
        if x >= self.tmxdata.width:
            return "air"

        if y >= self.tmxdata.height:
            return "air"

        return self.mapState[x][y][0]

    def getTileImage(self, x: int, y: int):
        if x >= self.tmxdata.width:
            return None

        if y >= self.tmxdata.height:
            return None

        return self.mapState[x][y][1]

    def setTileType(self, x: int, y: int, tileType: str):
        self.mapState[x][y] = (tileType, None)
