import pygame
from constants import TILE_SIZE, TILETYPES, EnumTileType, EnumTileAttr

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
        if self.kind == EnumTileAttr.VIDE:
            surface.fill((1, 5, 0))
            pygame.draw.rect(surface, (255, 255, 255), surface.get_rect(), 2)
            return

        if self.label:
            font = pygame.font.SysFont("Arial", tile_size // 2, bold=True)
            glyph = font.render(self.label, True, (255, 255, 255))
            surface.blit(glyph, glyph.get_rect(center=(tile_size // 2, tile_size // 2)))

TILEATTRS = {
    "L": lambda: TileAttr(kind=EnumTileAttr.ARRIVEE, label="L"),
    "C": lambda: TileAttr(kind=EnumTileAttr.PASSAGE, label="C"),
    "B": lambda: TileAttr(kind=EnumTileAttr.BONUS, label="B"),
    "V": lambda: TileAttr(kind=EnumTileAttr.VIDE, label=""),
    "Boost": lambda: TileAttr(kind=EnumTileAttr.BOOST, label=">>"),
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
        # self.block = None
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
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(TILETYPES[self.type].color)
        pygame.draw.rect(surface, TILETYPES[self.type].border_color, surface.get_rect(), 2)

        if self.attr is not None:
            self.attr.draw(surface, tile_size)

        self.sprite = surface
        return self.sprite