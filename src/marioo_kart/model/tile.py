import pygame
from constants import TILE_SIZE, TILETYPES, EnumTileAttr

class TileAttr:
    """Élément logique optionnel porté par une tuile (arrivée, checkpoint, bonus, vide)."""

    def __init__(self, kind: EnumTileAttr, label: str = ""):
        self.kind: EnumTileAttr = kind
        self.label = label

    def draw(self, surface: pygame.Surface, tile_size: int = TILE_SIZE) -> None:
        """Dessine l'attribut par-dessus la surface de la tuile."""
        if self.kind == "vide":
            surface.fill((1, 5, 0))
            pygame.draw.rect(surface, (255, 255, 255), surface.get_rect(), 2)
            return

        if self.label:
            font = pygame.font.SysFont("Arial", tile_size // 2, bold=True)
            glyph = font.render(self.label, True, (255, 255, 255))
            surface.blit(glyph, glyph.get_rect(center=(tile_size // 2, tile_size // 2)))

ATTR_BUILDERS = {
    "L": lambda: TileAttr(kind=EnumTileAttr.ARRIVEE, label="L"),
    "C": lambda: TileAttr(kind=EnumTileAttr.PASSAGE, label="C"),
    "B": lambda: TileAttr(kind=EnumTileAttr.BONUS, label="B"),
    "V": lambda: TileAttr(kind=EnumTileAttr.VIDE, label=""),
}

class BaseTile:
    """Représente une tuile individuelle sur le circuit

    Attributs
    --------
    col: int
        Indice de la colonne de la tuile
    row: int
        Indice de la ligne de la tuile
    sprite: pygame.Surface | None
        Surface graphique représentant la tuile
    """

    def __init__(self, col: int, row: int, attr = None):
        """Initialise une tuile de route avec ses coordonnées de colonne et de ligne

        Paramètres
        --------
        col: int
            Indice de la colonne
        row: int
            Indice de la ligne
        """
        self.col = col
        self.row = row
        self.type : EnumTileType | None
        self.attr: TileAttr = attr
        # self.block = None
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Génère et renvoie la surface graphique représentant la tuile de route

        Paramètres
        --------
        tile_size: int
            Taille de la tuile en pixels

        Retourne
        --------
        pygame.Surface
            Surface graphique de la tuile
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