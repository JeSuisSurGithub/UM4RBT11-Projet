from model.tile import BaseTile
from constants import TILE_SIZE

class Circuit:
    """Représente le circuit du jeu sous forme d'une grille de tuiles.

    Attributs
    ---------
    grid: list[list[BaseTile]]
        Grille bidimensionnelle représentant le circuit.
    rows: int
        Nombre de lignes dans la grille.
    cols: int
        Nombre de colonnes dans la grille.
    """

    def __init__(self,  grid: list[list[BaseTile]]):
        """Initialise le circuit avec une grille de tuiles donnée.

        Paramètres
        ----------
        grid: list[list[BaseTile]]
            Grille à deux dimensions représentant le circuit.
        """
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> BaseTile | None:
        """Récupère la tuile située à une colonne et une ligne données, ou None si hors limites

        Paramètres
        --------
        col: int
            Indice de la colonne
        row: int
            Indice de la ligne

        Retourne
        --------
        BaseTile | None
            La tuile correspondante ou None
        """
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> BaseTile | None:
        """Récupère la tuile située aux coordonnées en pixels (px, py).

        Paramètres
        ----------
        px: float
            Position horizontale en pixels.
        py: float
            Position verticale en pixels.

        Retourne
        --------
        BaseTile | None
            La tuile correspondante ou None.
        """
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Calcule et renvoie la largeur totale du circuit en pixels

        Retourne
        --------
        int
            Largeur totale en pixels
        """
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Calcule et renvoie la hauteur totale du circuit en pixels

        Retourne
        --------
        int
            Hauteur totale en pixels
        """
        return self.rows * TILE_SIZE

    def build_circuit(layout: list, name: str = "circuit") -> tuple[list[list], dict[str, tuple[int, int]]]:
        """Construit la grille d'un circuit à partir de sa matrice de caractères.

        La matrice contient GRID_ROWS lignes de GRID_COLS caractères, un caractère
        par tuile, lu selon layout[row][col]. Chaque ligne peut être une chaîne ou une
        liste de caractères. Les caractères '1' et '2' indiquent les positions de départ
        des deux joueurs.

        Paramètres
        ----------
        layout: list
            Matrice de caractères décrivant le circuit.
        name: str
            Nom du circuit, utilisé uniquement dans les messages d'erreur.

        Retourne
        --------
        tuple[list[list], dict[str, tuple[int, int]]]
            La grille de tuiles et un dictionnaire donnant la position de départ
            (col, row) de chaque joueur, par exemple {'1': (7, 1), '2': (8, 1)}.

        Lève
        ----
        ValueError
            Si la matrice n'a pas les bonnes dimensions ou s'il manque un départ.
        """
        lines = ["".join(row) for row in layout]
        if len(lines) != GRID_ROWS or any(len(line) != GRID_COLS for line in lines):
            raise ValueError(
                f"{name} : il faut {GRID_ROWS} lignes de {GRID_COLS} caractères")

        grid = []
        starts = {}
        for row, line in enumerate(lines):
            grid_row = []
            for col, letter in enumerate(line):
                # Lettre inconnue (ou bloc pas encore codé) : case de route par défaut
                tile = TILE_CLASSES.get(letter, BaseTile)(col=col, row=row)
                if letter in ("1", "2"):
                    starts[letter] = (col, row)
                    tile.block = StartBlock(col, row, int(letter))

                grid_row.append(tile)
            grid.append(grid_row)

        if "1" not in starts or "2" not in starts:
                raise ValueError(f"{name} : il faut un bloc '1' et un bloc '2'")
        return grid, starts
