import math
import pygame
from constants import (
    GRID_COLS,
    GRID_ROWS,
    TILE_SIZE,

    CAR_ACCEL,
    CAR_SPEED_MAX,
    CAR_BOOST_SPEED,
    CAR_STEERING_SPEED,
    CAR_MAX_STEERING,
    CAR_BRAKE_FORCE,
    CAR_AIR_FRICTION,
    CAR_WIDTH,
    CAR_HEIGHT,
    CAR_WHEELBASE,
    DRIFT_GRIP_RATIO,

    EnumTileAttr,
    EnumTileType,
    TILETYPES,
)

class Car:
    """Représente une voiture dans le jeu, gérant sa position, son vecteur vitesse, son orientation et son dérapage.

    Attributs
    ---------
    x: float
        Position horizontale de la voiture en pixels.
    y: float
        Position verticale de la voiture en pixels.
    speed: pygame.Vector2
        Vecteur vitesse de la voiture (pixels par image).
    angle: float
        Orientation de la voiture en degrés (0° vers le haut, sens anti-horaire positif).
    steer_agl: float
        Angle de braquage actuel des roues en degrés.
    tiletype: EnumTileType
        Type de terrain actif sous la voiture, utilisé pour lire ses paramètres dans TILETYPES.
    tileattr: EnumTileAttr
        Type d'attribut spécial actif sur la tuile
    last_non_void_tile_pos: Tuple[int, int]
        Coordonnées de la dernière tuile non vide
    is_drifting: bool
        Indique si la voiture est actuellement en dérapage.
    color: tuple[int, int, int]
        Couleur RGB principale de la voiture.
    sprite: pygame.Surface
        Surface graphique de base de la voiture.
    """
    def __init__(self, start_col: int, start_row: int, color: tuple[int, int, int] = (255, 0, 0)):
        """Initialise la voiture au centre d'une case de départ avec une vitesse et un braquage nuls.

        Paramètres
        ----------
        start_col: int
            Indice de colonne de la case de départ sur la grille.
        start_row: int
            Indice de ligne de la case de départ sur la grille.
        color: tuple[int, int, int]
            Couleur RGB de la voiture (rouge par défaut).
        """
        self.x: float = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y: float = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: pygame.Vector2 = pygame.Vector2(0.0, 0.0)
        self.angle: float = 0.0
        self.steer_agl: float = 0.0

        self.tiletype: EnumTileType = EnumTileType.ROUTE
        self.tileattr: EnumTileAttr = None
        self.last_non_void_tile_pos = (start_col, start_row)
        self.is_drifting: bool = False
        self.color = color
        self.sprite = self.build_sprite()

    def get_forward(self) -> pygame.Vector2:
        """Retourne le vecteur unitaire d'orientation (0° = haut, + = gauche)."""
        rad = math.radians(self.angle)
        return pygame.Vector2(-math.sin(rad), -math.cos(rad))

    def get_speed(self) -> float:
        """Retourne la vitesse signée le long de l'orientation de la voiture."""
        return self.speed.dot(self.get_forward())

    def accelerate(self, forward: float = 1.0) -> None:
        """Applique une poussée longitudinale (+ avant, - arrière) selon la traction du terrain.

        Paramètres
        ----------
        forward: float
            Facteur de poussée longitudinale (positif pour avancer, négatif pour reculer).

        Retourne
        --------
        None
        """
        traction = TILETYPES[self.tiletype].traction
        v_forward = self.get_forward()

        coef = (forward * CAR_ACCEL * traction)
        if self.tileattr != None and self.tileattr.kind == EnumTileAttr.BOOST:
            coef *= CAR_BOOST_SPEED

        self.speed += v_forward * coef

        if self.speed.length_squared() > 0:
            if self.tileattr != None and self.tileattr.kind == EnumTileAttr.BOOST:
                self.speed.clamp_magnitude_ip(CAR_SPEED_MAX + CAR_BOOST_SPEED)
            else:
                self.speed.clamp_magnitude_ip(CAR_SPEED_MAX)

    def steer(self, direction: int) -> None:
        """Modifie l'angle de braquage

        Paramètres
        ----------
        direction: int
            Direction du braquage (+1 pour gauche, -1 pour droite, 0 pour recentrer).

        Retourne
        --------
        None
        """
        if direction != 0:
            self.steer_agl += direction * CAR_STEERING_SPEED
        elif abs(self.steer_agl) <= CAR_STEERING_SPEED:
            self.steer_agl = 0.0

        else:   # Modification de l'angle de braquage selon le sens de la rotation
            if self.steer_agl > 0:
                self.steer_agl -= CAR_STEERING_SPEED
            else:
                self.steer_agl += CAR_STEERING_SPEED

        self.steer_agl = max(-CAR_MAX_STEERING, min(CAR_MAX_STEERING, self.steer_agl))

    def brake(self) -> None:
        """Freine si la voiture avance, puis passe en marche arrière une fois arrêtée.
        Retourne
        --------
        None
        """

        traction = TILETYPES[self.tiletype].traction
        forward_speed = self.get_speed()

        if forward_speed > 0:
            amount = min(forward_speed, CAR_BRAKE_FORCE * traction)
            v_forward = self.get_forward()
            self.speed -= v_forward * amount
        else:
            self.accelerate(-1.0)

    def update_orientation(self) -> None:
        """Fait pivoter la voiture selon sa vitesse signée et l'angle de braquage.
        Retourne
        --------
        None
        """
        turn_rate = self.get_speed() * math.tan(math.radians(self.steer_agl)) / CAR_WHEELBASE
        self.angle += math.degrees(turn_rate)

    def apply_friction(self) -> None:
        """Applique les frottements de l'air sur la vitesse.
        Retourne
        --------
        None
        """
        self.speed *= 1.0 - CAR_AIR_FRICTION
        if self.speed.length() < 0.01:
            self.speed = pygame.Vector2(0.0, 0.0)

    def apply_grip(self) -> None:
        """Réduit la vitesse latérale selon l'adhérence, détecte le dérapage et applique la friction de glisse.
        Retourne
        --------
        None
        """
        v_forward = self.get_forward()
        speed = self.get_speed()

        v_lat = self.speed - v_forward * speed
        lat_speed = v_lat.length()

        max_grip = TILETYPES[self.tiletype].grip
        if self.is_drifting:
            max_grip *= DRIFT_GRIP_RATIO

        self.is_drifting = lat_speed > max_grip
        if lat_speed > 0:
            cancelled = min(lat_speed, max_grip)
            ratio = cancelled / lat_speed
            self.speed -= v_lat * ratio

        if self.is_drifting:
            drift_grip = TILETYPES[self.tiletype].drift_grip
            self.speed *= 1.0 - drift_grip

    def apply_tile(self, tiletype, tile_cr, tileattr) -> None:
        """Met à jour le type de terrain actif sous la voiture.

        Paramètres
        ----------
        tiletype: EnumTileType
            Type de terrain correspondant à une clé de TILETYPES.
        tile_cr: Tuple[int, int]
            Position Column, Rows de la tuile
        tilattr: EnumTileAttr
            Attribut spécial de la tuile
        Retourne
        --------
        None
        """
        if tiletype != EnumTileType.VIDE:
            if tileattr != None and tileattr.kind == EnumTileAttr.PASSAGE :
                self.last_non_void_tile_pos = tile_cr

        self.tiletype = tiletype
        self.tileattr = tileattr

    def update_position(self) -> None:
        """Applique les frottements, met à jour l'orientation et l'adhérence, puis déplace la voiture.
        Retourne
        --------
        None
        """
        self.apply_friction()
        self.update_orientation()
        self.apply_grip()


        self.x += self.speed.x
        self.y += self.speed.y
        self.snap_back()

    def snap_back(self) -> None:
        """Maintient la voiture hors du vide et des limites de la grille et annule sa vitesse.
        Retourne
        --------
        None
        """
        margin = CAR_HEIGHT / 2
        max_x = GRID_COLS * TILE_SIZE - margin
        max_y = GRID_ROWS * TILE_SIZE - margin

        if self.tiletype == EnumTileType.VIDE or (not (margin <= self.x <= max_x and margin <= self.y <= max_y)):
            self.x = self.last_non_void_tile_pos[0] * TILE_SIZE + TILE_SIZE // 2
            self.y = self.last_non_void_tile_pos[1] * TILE_SIZE + TILE_SIZE // 2
            self.speed = pygame.Vector2(0.0)

    def build_sprite(self) -> pygame.Surface:
        """Crée et retourne la surface graphique représentant la voiture avant rotation.

        Retourne
        --------
        pygame.Surface
            Surface transparente contenant la carrosserie et le pare-brise de la voiture.
        """
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, self.color, (0, 0, CAR_WIDTH, CAR_HEIGHT), border_radius=5)
        pygame.draw.rect(surf, (255, 200, 200), (4, 4, CAR_WIDTH - 8, 12), border_radius=3)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]: 
        """Retourne le sprite pivoté selon l'angle courant et son rectangle centré sur la voiture.
        Retourne
        --------
        Tuple[pygame.Surface, pygame.Rect]
            Sprite pivoté et rectangle centré sur la position de la voiture.
        """
        rotated = pygame.transform.rotate(self.sprite, self.angle)

        if self.tileattr != None and self.tileattr.kind == EnumTileAttr.BOOST:
            if (pygame.time.get_ticks() // 33) % 2 == 0:
                rotated = pygame.Surface(rotated.get_size(), pygame.SRCALPHA)

        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect