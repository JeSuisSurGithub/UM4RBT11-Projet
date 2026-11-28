import pygame
from constants import (GameState,
    GRID_ROWS, GRID_COLS, TILE_SIZE, EnumTileType, TOURS,
    TILETYPES, CIRCUITS, TERRAIN_CHARS, PLAYER_COLORS, EnumTileAttr)
from model.car import Car
from model.circuit import Circuit
from model.tile import BaseTile, TileAttr, ATTR_BUILDERS


class GameModel:
    """Représente le modèle global du jeu, gérant l'état actuel, le circuit et la voiture

    Attributs
    --------
    state: str
        État actuel du jeu (menu, course, etc.)
    circuit: Circuit | None
        Circuit chargé dans la partie
    car: Car | None
        Voiture présente dans la partie
    """

    def __init__(self):
        """Initialise le modèle du jeu avec un état initial de menu et aucun circuit ni voiture"""
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []
        self.selected_circuit: int = 0
        self.pointpassage: list[set] = []
        self.passed: list[set] = []
        self.tours: list[int] = []
        self.on_finish: list[bool] = []

    def load_circuit(self, choice) -> None:
        """Charge ou initialise le circuit (1 ou 2) du jeu sous forme d'une grille et fait apparaître la voiture"""

        if choice == pygame.K_1:
            self.selected_circuit = 0
            # BaseTile.color = C1_COLOR
        elif choice == pygame.K_2:
            self.selected_circuit = 1
            # BaseTile.color = C2_COLOR
        elif choice == pygame.K_3:
            self.selected_circuit = 2
            # BaseTile.color = C3_COLOR

         
        name, layout = CIRCUITS[self.selected_circuit]
        grid, starts = self.build_grid(layout, name)
        self.circuit = Circuit(grid=grid)
        self.spawn_cars(starts)
        self.pointpassage = self.find_point_passage()
        self.passed = [set() for _ in self.cars]
        self.tours = [0 for _ in self.cars]
        self.on_finish = [False for _ in self.cars]
        self.winner = None

    def select_next_circuit(self) -> None:
        '''Selects the next circuit in the menu, wrapping around if necessary.
        Returns:
            None
        '''
        self.selected_circuit = (self.selected_circuit + 1) % len(CIRCUITS)
 
    def select_previous_circuit(self) -> None:
        '''Selects the previous circuit in the menu, wrapping around if necessary.
        Returns:
            None
        '''
        self.selected_circuit = (self.selected_circuit - 1) % len(CIRCUITS)

    def build_grid(self, layout: list, name: str) -> tuple[list[list[BaseTile]], dict[str, tuple[int, int]]]:
        """Construit la grille de BaseTile à partir d'une matrice de caractères.

        - 'R', 'I', 'H' définissent le terrain (route, glace, herbe).
        - 'L', 'C', 'B', 'V' ajoutent un TileAttr posé sur une tuile (par défaut ROUTE).
        - '1' et '2' enregistrent les positions de départ sur une tuile ROUTE.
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
                attr = ATTR_BUILDERS[char]() if char in ATTR_BUILDERS else None

                if char in ("1", "2"):
                    starts[char] = (col, row)

                tile = BaseTile(col=col, row=row, attr=attr)
                tile.type = tile_type
                grid_row.append(tile)

            grid.append(grid_row)

        if "1" not in starts or "2" not in starts:
            raise ValueError(f"{name} : il faut un bloc '1' et un bloc '2'")

        return grid, starts

    def spawn_cars(self, starts: dict) -> None:
        '''Spawns the two cars on the starting positions of the circuit.
        Parameters:
            starts (dict): The starting position (col, row) of each player, e.g. {'1': (7, 1), '2': (8, 1)}.
        Returns:
            None'''
        self.cars = [Car(*starts["1"], PLAYER_COLORS[0]), #lieu de spawn 
                     Car(*starts["2"], PLAYER_COLORS[1])]
        
        
    def update(self) -> None:
        '''Updates the game state, including the cars' positions if racing.
        Returns:
            None'''
        if self.state != GameState.RACING or self.circuit is None:
            return
        if self.winner is not None:
            return 
        for car in self.cars:

            tile = self.circuit.get_tile_at_pixel(car.x, car.y)
            if tile is not None:
                car.apply_terrain(tile.type)
            car.update_position()
        self.update_laps()


    def find_point_passage(self) -> list[set[tuple[int, int]]]:
        """Regroupe les cases contenant un attribut PASSAGE adjacent."""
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
        """Compte un tour quand une voiture entre sur la ligne d'arrivée après avoir franchi tous
        les points de passage ; la première à atteindre TOURS tours gagne la course.
        """
        for i, car in enumerate(self.cars):
            tile = self.circuit.get_tile_at_pixel(car.x, car.y)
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
                self.tours[i] += 1
                self.passed[i].clear()
                if self.tours[i] >= TOURS and self.winner is None:
                    self.winner = i

            self.on_finish[i] = on_finish



    def nokey(self) -> None:
        """Traite le cas ou aucune touche est appuyée durant la course (Racing = True)"""
        if self.state != GameState.RACING or self.circuit is None:
            return 
        if self.car.speed.magnitude() != 0.0 : 
            self.car.speed = pygame.Vector(0.0)