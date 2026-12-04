import pygame
from constants import (GameState,
    GRID_ROWS, GRID_COLS, TILE_SIZE, PLAYER_COLORS,
    EnumTileType, EnumTileAttr)
from model.car import Car
from model.circuit import (Circuit, CIRCUITS, TERRAIN_CHARS)
from model.tile import (BaseTile, TILEATTRS)


class GameModel:
    """Représente le modèle global du jeu, gérant l'état, le circuit, les voitures et les LAPS.

    Attributs
    ---------
    state: str
        État actuel du jeu (menu, choix de circuit, course, pause).
    circuit: Circuit | None
        Circuit chargé dans la partie.
    cars: list[Car]
        Liste des voitures en course.
    selected_circuit: int
        Index du circuit sélectionné dans CIRCUITS.
    pointpassage: list[set[tuple[int, int]]]
        Groupes de cases de points de passage adjacentes.
    passed: list[set[int]]
        Indices des points de passage franchis par chaque joueur sur le tour courant.
    LAPS: list[int]
        Nombre de LAPS validés par chaque joueur.
    on_finish: list[bool]
        État de présence de chaque joueur sur la ligne d'arrivée à l'image précédente.
    winner: int | None
        Index du joueur gagnant, ou None tant que la course n'est pas terminée.
    """

    def __init__(self):
        """Initialise le modèle du jeu avec un état initial de menu et aucun circuit ni voiture"""
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []
        self.selected_circuit: int = 0
        self.pointpassage: list[set] = []
        self.passed: list[set] = []
        self.LAPS: list[int] = []
        self.on_finish: list[bool] = []
        self.ckt_laps = None

    def load_circuit(self) -> None:
        """Charge le circuit choisi, place les voitures et réinitialise l'état de la course.

           Retourne:
           ---------
               None
           """

        name, layout, laps = CIRCUITS[self.selected_circuit]
        self.ckt_laps = laps
        grid, starts = self.build_grid(layout, name)
        self.circuit = Circuit(grid=grid)
        self.spawn_cars(starts)
        self.pointpassage = self.find_point_passage()
        self.passed = [set() for _ in self.cars]
        self.laps = [0 for _ in self.cars]
        self.on_finish = [False for _ in self.cars]
        self.winner = None

    def select_next_circuit(self) -> None:
        '''Selectionne le prochain circuit dans le menu en utilisant la touche suivante (flèche en bas).
        Retourne:
        ---------
            None
        '''
        self.selected_circuit = (self.selected_circuit + 1) % len(CIRCUITS)

    def select_previous_circuit(self) -> None:
        '''Selectionne le circuit précédent dans le menu, en l'entourant si nécessaire.
        Retourne:
        ---------
            None
        '''
        self.selected_circuit = (self.selected_circuit - 1) % len(CIRCUITS)

    def build_grid(self, layout: list, name: str) -> tuple[list[list[BaseTile]], dict[str, tuple[int, int]]]:
        """Construit la grille de BaseTile à partir d'une matrice de caractères (voir constants.py).

        Paramètres
        ----------
        layout: list
            Matrice représentant le circuit.
        name: str
            Nom du circuit utilisé dans les messages d'erreur.

        Retourne:
        ---------
        tuple[list[list[BaseTile]], dict[str, tuple[int, int]]]
            Grille bidimensionnelle de BaseTile et dictionnaire des positions de départ ('1' et '2').
        """
        lines = ["".join(row) for row in layout]
        if len(lines) != GRID_ROWS or any(len(line) != GRID_COLS for line in lines):
            raise ValueError(f"{name} : il faut {GRID_ROWS} lignes de {GRID_COLS} caractères")

        grid: list[list[BaseTile]] = []
        starts: dict[str, tuple[int, int]] = {}

        for row, line in enumerate(lines):
            grid_row: list[BaseTile] = []
            for col, char in enumerate(line):
                tile_type = TERRAIN_CHARS.get(char, EnumTileType.ROUTE)
                attr = None
                if char in TILEATTRS:
                    attr = TILEATTRS[char]()

                if attr != None and attr.kind in [EnumTileAttr.DEPART1, EnumTileAttr.DEPART2]:
                    starts[char] = (col, row)

                tile = BaseTile(col=col, row=row, attr=attr)
                tile.type = tile_type
                grid_row.append(tile)

            grid.append(grid_row)

        if "1" not in starts or "2" not in starts:
            raise ValueError(f"{name} : il faut un bloc '1' et un bloc '2'")

        return grid, starts

    def spawn_cars(self, starts: dict) -> None:
        """Place les voitures des deux joueurs sur leurs cases de départ.

        Paramètres
        ----------
        starts: dict[str, tuple[int, int]]
            Coordonnées de grille (col, row) pour '1' et '2'.

        Retourne:
        ---------
        None
        """
        self.cars = [Car(*starts["1"], PLAYER_COLORS[0]),
                     Car(*starts["2"], PLAYER_COLORS[1])]

    def update(self) -> None:
        """Met à jour le terrain actif, la physique des voitures et le comptage des LAPS.

           Retourne:
           ---------
           None
        """

        if self.state != GameState.RACING or self.circuit is None:
            return
        if self.winner is not None:
            return
        for car in self.cars:
            tile, col, row = self.circuit.get_tile_at_pixel(car.x, car.y)
            if tile is not None:
                car.apply_tile(tile.type, (col, row), tile.attr)
            car.update_position()
        self.update_laps()


    def find_point_passage(self) -> list[set[tuple[int, int]]]:
        """Regroupe les cases contenant un attribut PASSAGE adjacent en points de passage.

        Retourne
        --------
        list[set[tuple[int, int]]]
            Liste des ensembles de coordonnées (col, row) formant chaque point de passage.
        """
        cells = {
            (col, row)
            for row, line in enumerate(self.circuit.grid)
            for col, tile in enumerate(line)
            if tile.attr is not None and tile.attr.kind == EnumTileAttr.PASSAGE
        }
        groups: list[set[tuple[int, int]]] = []
        while cells:
            first = cells.pop()
            group = {first}
            to_visit = [first]
            while to_visit:
                col, row = to_visit.pop()
                for neighbour in ((col + 1, row), (col - 1, row), (col, row + 1), (col, row - 1)):
                    if neighbour in cells:
                        cells.remove(neighbour)
                        group.add(neighbour)
                        to_visit.append(neighbour)
            groups.append(group)
        return groups

    def update_laps(self) -> None:
        """Valide les points de passage, incrémente les LAPS sur la ligne d'arrivée et détecte le vainqueur.
           Retourne:
           ---------
           None
        """
        for i, car in enumerate(self.cars):
            tile, _, _ = self.circuit.get_tile_at_pixel(car.x, car.y)
            cell = (int(car.x // TILE_SIZE), int(car.y // TILE_SIZE))

            attr = getattr(tile, "attr", None) if tile is not None else None
            on_finish = attr is not None and attr.kind == EnumTileAttr.ARRIVEE
            on_passage = attr is not None and attr.kind == EnumTileAttr.PASSAGE

            if on_passage and not on_finish:
                for number, group in enumerate(self.pointpassage):
                    if cell in group:
                        self.passed[i].add(number)

            if (
                on_finish
                and not self.on_finish[i]
                and len(self.passed[i]) == len(self.pointpassage)
            ):
                self.laps[i] += 1
                self.passed[i].clear()
                if self.laps[i] >= self.ckt_laps and self.winner is None:
                    self.winner = i
                    self.state = GameState.END

            self.on_finish[i] = on_finish