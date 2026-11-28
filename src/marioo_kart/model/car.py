import math
import pygame
from constants import (
    CAR_ACCEL,
    CAR_SPEED_MAX,
    CAR_STEERING_SPEED,
    CAR_MAX_STEERING,
    CAR_BRAKE_FORCE,
    CAR_AIR_FRICTION,
    CAR_WIDTH,
    CAR_HEIGHT,
    CAR_WHEELBASE,
    DRIFT_GRIP_RATIO,
    TILE_SIZE,
    GRID_COLS,
    GRID_ROWS,
    EnumTileType,
    TILETYPES,
)

class Car:
    """Représente une voiture avec vecteur vitesse pygame.Vector2 et physique de dérapage."""

    def __init__(self, start_col: int, start_row: int, color: tuple[int, int, int] = (255, 0, 0)):
        self.x: float = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y: float = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: pygame.Vector2 = pygame.Vector2(0.0, 0.0)
        self.angle: float = 0.0
        self.steer_agl: float = 0.0

        self.tiletype: EnumTileType = EnumTileType.ROUTE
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
        """Applique une poussée longitudinale (+ avant, - arrière)."""
        traction = TILETYPES[self.tiletype].traction
        v_forward = self.get_forward()

        self.speed += v_forward * (forward * CAR_ACCEL * traction)

        if self.speed.length_squared() > 0:
            self.speed.clamp_magnitude_ip(CAR_SPEED_MAX)

    def steer(self, direction: int) -> None:
        """Modifie l'angle de braquage (+1 gauche, -1 droite, 0 recentrage)."""
        if direction != 0:
            self.steer_agl += direction * CAR_STEERING_SPEED
        elif abs(self.steer_agl) <= CAR_STEERING_SPEED:
            self.steer_agl = 0.0
        else:
            self.steer_agl -= math.copysign(CAR_STEERING_SPEED, self.steer_agl)

        self.steer_agl = max(-CAR_MAX_STEERING, min(CAR_MAX_STEERING, self.steer_agl))

    def brake(self) -> None:
        """Freine si la voiture avance, puis passe en marche arrière une fois arrêtée."""

        traction = TILETYPES[self.tiletype].traction
        forward_speed = self.get_speed()

        if forward_speed > 0:
            amount = min(forward_speed, CAR_BRAKE_FORCE * traction)
            v_forward = self.get_forward()
            self.speed -= v_forward * amount
        else:
            self.accelerate(-1.0)

    def update_orientation(self) -> None:
        """Fait pivoter la voiture selon sa vitesse signée et l'angle de braquage."""
        turn_rate = self.get_speed() * math.tan(math.radians(self.steer_agl)) / CAR_WHEELBASE
        self.angle += math.degrees(turn_rate)

    def apply_friction(self) -> None:
        """Applique les frottements de l'air sur la vitesse."""
        self.speed *= 1.0 - CAR_AIR_FRICTION
        if self.speed.length() < 0.01:
            self.speed = pygame.Vector2(0.0, 0.0)

    def apply_grip(self) -> None:
        """Réduit la vitesse latérale selon l'adhérence, détecte le dérapage et applique la friction de glisse."""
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

    def apply_terrain(self, tiletype) -> None:
        """Met à jour le terrain actif sous la voiture."""
        self.tiletype = tiletype

    def update_position(self) -> None:
        """Met à jour frottements, orientation, adhérence latérale et position."""
        self.apply_friction()
        self.update_orientation()
        self.apply_grip()
        self.x += self.speed.x
        self.y += self.speed.y
        self.keep_on_screen()

    def keep_on_screen(self) -> None:
        """Empêche la voiture de sortir de la grille du circuit."""
        margin = CAR_HEIGHT / 2
        max_x = GRID_COLS * TILE_SIZE - margin
        max_y = GRID_ROWS * TILE_SIZE - margin

        if not (margin <= self.x <= max_x and margin <= self.y <= max_y):
            self.x = max(margin, min(max_x, self.x))
            self.y = max(margin, min(max_y, self.y))
            self.speed = pygame.Vector2(0.0, 0.0)

    def build_sprite(self) -> pygame.Surface:
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, self.color, (0, 0, CAR_WIDTH, CAR_HEIGHT), border_radius=5)
        pygame.draw.rect(surf, (255, 200, 200), (4, 4, CAR_WIDTH - 8, 12), border_radius=3)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        rotated = pygame.transform.rotate(self.sprite, self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect