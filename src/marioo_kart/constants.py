WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
WINDOW_CX = WINDOW_WIDTH // 2
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

CAR_ACCEL = 0.2
CAR_WIDTH = 30
CAR_HEIGHT = 50

CAR_SPEED_MAX = CAR_ACCEL*100

CAR_MAX_STEERING = 20     # max de comment ça tourne 
CAR_STEERING_SPEED = 2    # vitesse de comment ça tourne
CAR_WHEELBASE = 40        # longueur entre l'anavant et l'arreiere 

PLAYER_COLORS = [(255, 0, 0), (45, 87, 36)]   # rouge -> 1 et vertt -> 2 c'est parce que pygame fait automatiquement une voiture rouge et pk pas en faire une d'une autre couleur

CAR_BRAKE_FORCE = 0.1      # force de freinage
CAR_AIR_FRICTION = 0.015   # frottements de l'air
DRIFT_GRIP_RATIO = 0.2     # ça grippe moins quand on glisse

COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)

class GameState:
    """Définit les différents états possibles du jeu

    Attributs
    --------
    MENU: str
        État correspondant au menu principal
    CIRCUIT: str 
        Etat pour choisir le circuit
    RACING: str
        État correspondant à la course en cours
    PAUSED: str
        Etat de pause dans le jeu
    """
    MENU = "menu"
    CIRCUIT = "circuit"
    RACING = "racing"
    PAUSE = "pause"

class EnumTileAttr:
    ARRIVEE = "ARRIVEE"
    PASSAGE = "PASSAGE"
    BONUS = "BONUS"
    VIDE = "VIDE"


class EnumTileType:
    ROUTE = "ROUTE"
    GLACE = "GLACE"
    HERBE = "HERBE"

class TileType:
    def __init__(self, color, border_color, grip, drift_grip, traction):
        self.color = color
        self.border_color = border_color
        self.grip = grip
        self.drift_grip = drift_grip
        self.traction = traction

TILETYPES = {
    EnumTileType.ROUTE:
        TileType(
            color = (80, 80, 90),
            border_color = (60, 60, 70),
            grip = 0.1,
            drift_grip = 0.05,
            traction = 2.0,
        ),
    EnumTileType.GLACE:
        TileType(
            color = (78, 222, 212),
            border_color = (60, 60, 70),
            grip = 0.012,
            drift_grip = 0.001,
            traction = 0.3,
        ),
    EnumTileType.HERBE:
        TileType(
            color = (34, 139, 34),
            border_color = (79, 214, 79),
            grip = 0.009,
            drift_grip = 0.05,
            traction = 0.5,
        ),
}

TOURS = 1

TERRAIN_CHARS = {
    "R": EnumTileType.ROUTE,
    "I": EnumTileType.GLACE,
    "H": EnumTileType.HERBE,
}

CIRCUITS = [
    ("Circuit 1", [
        "RRRRRRRRRRRRRRRR",
        "RRRRRRR12RRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "RRRRRRRCRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "LLLLLLLLLLLLLLLL",
        "RRRRRRRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "RRRRRVRRRRCRRRRR",
        "RRRRRBBRRRRRRRRR",
    ]),
    ("Circuit 2", [
        "RRRRRRRRRLRRRRRR",
        "RRRRRRRRVRRRRRRR",
        "RRRRRCRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "HHHHHHHHHHHHHHHH",
        "HHHHHHHHCHHHHHHH",
        "HHHHHHHHHHHHHHHH",
        "HHHHHHHHHHHHHHHH",
        "RRRRRBRRRRRCRRRR",
        "RR12RRRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
    ]),
    ("Circuit 3", [
        "RBRRRRRRRLRRRRRR",
        "RRVRCRRRRRRRRRRR",
        "RRIIIIIIIIIIIIRR",
        "RRIIIIIIIIIIIIRR",
        "RRIIIIRRRRIIIIRR",
        "RRIIIIRRRRIIIIRR",
        "RRIIIIRRRCIIIIRR",
        "RRIIIIIIIIIIIIRR",
        "RRIIIIIIIIIIIIRR",
        "RRRRRRRRRRRRRRRR",
        "RRRRRR12RRRRRRRR",
        "RRRRRRRRRRRRRRRR",
]),
]

