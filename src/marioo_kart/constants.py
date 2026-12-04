WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
WINDOW_CX = WINDOW_WIDTH // 2
FPS = 60

TITLE_STR = "Free Kart 2D - '26 Edition"
TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

CAR_ACCEL = 0.1

CAR_BOOST_SPEED = 1.5
CAR_WIDTH = 30
CAR_HEIGHT = 50

CAR_SPEED_MAX = CAR_ACCEL*100

CAR_MAX_STEERING = 20     # Braquage maximum
CAR_STEERING_SPEED = 2    # Vitesse de braquage
CAR_WHEELBASE = 40        # longueur entre l'anavant et l'arreiere

PLAYER_COLORS = [(255, 0, 0), (45, 87, 36)] # J1 Route, J2 Vert

CAR_BRAKE_FORCE = 0.1      # force de freinage
CAR_AIR_FRICTION = 0.015   # frottements de l'air
DRIFT_GRIP_RATIO = 0.2     # ça grippe moins quand on glisse

COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
FONT_NAME = "Arial"

LAPS = 2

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
    END: str
        Etat quand un des deux joueurs a gagné
    """
    MENU = "menu"
    CIRCUIT = "circuit"
    RACING = "racing"
    PAUSE = "pause"
    END = "end"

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
    """
    DEPART1 = "DEPART1"
    DEPART2 = "DEPART2"
    ARRIVEE = "ARRIVEE"
    PASSAGE = "PASSAGE"
    BONUS = "BONUS"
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
    VIDE: str
        Terrain de case vide / obstacle.
    """
    ROUTE = "ROUTE"
    GLACE = "GLACE"
    HERBE = "HERBE"
    TERRE = "TERRE"
    VIDE = "VIDE"

