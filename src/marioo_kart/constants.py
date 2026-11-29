WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
WINDOW_CX = WINDOW_WIDTH // 2
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

CAR_ACCEL = 0.1
CAR_BOOST_SPEED = 3
CAR_WIDTH = 30
CAR_HEIGHT = 50

CAR_SPEED_MAX = CAR_ACCEL*100
CAR_BOOST_SPEED = 3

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
    """Définit les différents types d'attributs spéciaux d'une tuile (pour les blocs).

    Attributs
    ---------
    ARRIVEE: str
        Attribut de ligne d'arrivée.
    PASSAGE: str
        Attribut de point de passage / checkpoint.
    BONUS: str
        Attribut de case bonus.
    BOOST: str
        Attribut de case boost.
    VIDE: str
        Attribut de case vide / obstacle.
    """
    DEPART1 = "DEPART1"
    DEPART2 = "DEPART2"
    ARRIVEE = "ARRIVEE"
    PASSAGE = "PASSAGE"
    BONUS = "BONUS"
    VIDE = "VIDE"
    BOOST = "BOOST"


class EnumTileType:
    """Définit les différents types de terrain d'une tuile.

    Attributs
    ---------
    ROUTE: str
        Terrain de route standard.
    GLACE: str
        Terrain glacé à faible adhérence.
    HERBE: str
        Terrain d'herbe ralentissant la voiture.
    """
    ROUTE = "ROUTE"
    GLACE = "GLACE"
    HERBE = "HERBE"
    TERRE = "TERRE"
    BOOST = "BOOST"
    VIDE = "VIDE"

class TileType:
    """Regroupe les propriétés physiques et visuelles associées à un type de terrain.

    Attributs
    ---------
    color: tuple[int, int, int]
        Couleur RGB de remplissage de la tuile.
    border_color: tuple[int, int, int]
        Couleur RGB de la bordure de la tuile.
    grip: float
        Adhérence latérale maximale de la voiture sur ce terrain.
    drift_grip: float
        Friction appliquée pendant un dérapage sur ce terrain.
    traction: float
        Coefficient multiplicateur d'accélération et de freinage sur ce terrain.
    """
    def __init__(self, color, border_color, grip, drift_grip, traction):
        """Initialise les paramètres physiques et d'affichage d'un type de terrain.

        Paramètres
        ----------
        color: tuple[int, int, int]
            Couleur RGB de remplissage de la tuile.
        border_color: tuple[int, int, int]
            Couleur RGB de la bordure de la tuile.
        grip: float
            Adhérence latérale maximale sur ce terrain.
        drift_grip: float
            Friction de glisse pendant un dérapage.
        traction: float
            Coefficient de traction pour l'accélération et le freinage.

        Retourne
        --------
        None
        """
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
    EnumTileType.TERRE:
        TileType(
            color = (20, 200, 20),
            border_color = (10, 150, 10),
            grip = 0.009,
            drift_grip = 0.01,
            traction = 0.5,
        ),
    EnumTileType.BOOST:
        TileType(
            color = (255, 170, 0),
            border_color = (250, 160, 10),
            grip = 0.3,
            drift_grip = 0.05,
            traction = 3,
        ),
    EnumTileType.VIDE:
        TileType(
            color = (0, 0, 0),
            border_color = (250, 250, 250),
            grip = 1,
            drift_grip = 1,
            traction = 1,
        )
}

TOURS = 1

TERRAIN_CHARS = {
    "R": EnumTileType.ROUTE,
    "I": EnumTileType.GLACE,
    "H": EnumTileType.HERBE,
    "T": EnumTileType.TERRE,
    "S": EnumTileType.BOOST,
    "V": EnumTileType.VIDE,
}

CIRCUITS = [
    ("Circuit 1", [
        "RRRRRRRRRRRRRRRR",
        "RRRRRRR12RRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "TTTTTTTVVTTTTTTT",
        "RRRRRRRRRRRRRVVV",
        "RRRRRRRCRRRRRVVV",
        "RRRRRRRRRRRRRVVV",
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
        "RRRRRRRRRRVVRRRR",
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