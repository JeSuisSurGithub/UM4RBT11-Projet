import pygame
from constants import FONT_NAME, TILE_SIZE, EnumTileType, EnumTileAttr

class TileAttr:
    """Élément logique optionnel porté par une tuile (arrivée, checkpoint, bonus, vide).

    Attributs
    ---------
    kind: EnumTileAttr
        Nature de l'attribut porté par la tuile.
    label: str
        Texte affiché au centre de la tuile lorsque l'attribut a un libellé.
    """
    def __init__(self, kind: EnumTileAttr, label: str = ""):
        """Initialise un attribut de tuile avec son type et son libellé éventuel.

        Paramètres
        ----------
        kind: EnumTileAttr
            Nature de l'attribut (arrivée, point de passage, bonus ou vide).
        label: str
            Chaîne affichée sur la tuile (chaîne vide par défaut).

        Retourne
        --------
        None
        """
        self.kind: EnumTileAttr = kind
        self.label = label

    def draw(self, surface: pygame.Surface, tile_size: int = TILE_SIZE) -> None:
        """Dessine l'attribut par-dessus la surface de la tuile.

        Paramètres
        ----------
        surface: pygame.Surface
            Surface graphique de la tuile sur laquelle dessiner l'attribut.
        tile_size: int
            Taille d'une tuile en pixels.

        Retourne
        --------
        None
        """

        if self.label:
            font = pygame.font.SysFont(FONT_NAME, tile_size // 2, bold=True)
            glyph = font.render(self.label, True, (255, 255, 255))
            surface.blit(glyph, glyph.get_rect(center=(tile_size // 2, tile_size // 2)))

TILEATTRS = {
    "1": lambda: TileAttr(kind=EnumTileAttr.DEPART1, label="1"),
    "2": lambda: TileAttr(kind=EnumTileAttr.DEPART2, label="2"),
    "L": lambda: TileAttr(kind=EnumTileAttr.ARRIVEE, label="L"),
    "C": lambda: TileAttr(kind=EnumTileAttr.PASSAGE, label="C"),
    "B": lambda: TileAttr(kind=EnumTileAttr.BOOST, label="B"),
}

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
            traction = 2,
        ),
    EnumTileType.GLACE:
        TileType(
            color = (78, 222, 212),
            border_color = (60, 60, 70),
            grip = 0.001,
            drift_grip = 0.001,
            traction = 0.5,
        ),
    EnumTileType.HERBE:
        TileType(
            color = (34, 139, 34),
            border_color = (79, 214, 79),
            grip = 0.01,
            drift_grip = 0.02,
            traction = 1,
        ),
    EnumTileType.TERRE:
        TileType(
            color = (84, 24, 15),
            border_color = (96, 36, 25),
            grip = 0.005,
            drift_grip = 0.01,
            traction = 1,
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


class BaseTile:
    """Représente une tuile individuelle sur le circuit.

    Attributs
    ---------
    col: int
        Indice de la colonne de la tuile.
    row: int
        Indice de la ligne de la tuile.
    type: EnumTileType | None
        Type de terrain de la tuile dans TILETYPES.
    attr: TileAttr | None
        Attribut optionnel porté par la tuile.
    sprite: pygame.Surface | None
        Surface graphique mise en cache représentant la tuile.
    """

    def __init__(self, col: int, row: int, attr = None):
        """Initialise une tuile avec ses coordonnées de colonne et de ligne et un attribut optionnel.

        Paramètres
        ----------
        col: int
            Indice de la colonne.
        row: int
            Indice de la ligne.
        attr: TileAttr | None
            Attribut logique optionnel associé à la tuile.

        Retourne
        --------
        None
        """
        self.col = col
        self.row = row
        self.type : EnumTileType | None
        self.attr: TileAttr = attr
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Génère et renvoie la surface graphique représentant la tuile.

        Paramètres
        ----------
        tile_size: int
            Taille de la tuile en pixels.

        Retourne
        --------
        pygame.Surface
            Surface graphique de la tuile.
        """
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        surface = pygame.Surface((tile_size, tile_size), pygame.SRCALPHA)
        surface.fill(TILETYPES[self.type].color)
        # pygame.draw.rect(surface, TILETYPES[self.type].border_color, surface.get_rect(), 2)

        if self.attr is not None:
            self.attr.draw(surface, tile_size)

        self.sprite = surface
        return self.sprite