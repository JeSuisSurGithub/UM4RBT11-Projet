from tkinter import font

import pygame
from constants import (
    TITLE_STR,
    FPS, WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE, WINDOW_CX, PLAYER_COLORS,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER, FONT_NAME,
    GameState
)
from model.circuit import CIRCUITS
from model.game_model import GameModel


class GameView:
    """Gère l'affichage graphique du jeu, incluant les menus et la vue de la course

    Attributs
    --------
    screen: pygame.Surface
        Surface principale de l'écran sur laquelle dessiner
    font: pygame.font.Font
        Police de caractères utilisée pour le texte
    """

    def __init__(self, screen: pygame.Surface):
        """Initialise la vue du jeu avec la surface d'affichage principale et la police par défaut

        Paramètres
        --------
        screen: pygame.Surface
            Surface de la fenêtre du jeu
        """
        self.screen = screen
        self.font = pygame.font.SysFont(FONT_NAME, 24)

    def draw(self, model: GameModel) -> None:
        """Met à jour l'affichage de l'écran en fonction de l'état actuel du modèle de jeu

        Paramètres
        --------
        model: GameModel
            Modèle contenant l'état actuel du jeu
        """
        self.screen.fill(COLOR_BG)
        pygame.display.set_caption(f"{TITLE_STR} - {model.state.capitalize()}")
        if model.state == GameState.MENU:
            self._draw_menu(model)

        if model.state == GameState.CIRCUIT:
            self._draw_circuit(model)

        elif model.state == GameState.RACING:
            self._draw_racing(model)

        elif model.state == GameState.PAUSE:
            self._draw_pause(model)

        elif model.state == GameState.END:
            self._draw_race_info(model)
        pygame.display.flip()

    def _draw_drop_list(self, model: GameModel, options: list, highlight: int = -1):
        """Dessine une liste verticale de boutons d'options centrés à l'écran.

        Paramètres
        ----------
        model: GameModel
            Modèle contenant l'état actuel du jeu.
        options: list
            Liste de tuples (libellé, état_cible) représentant chaque option.
        highlight: int
            Indice de l'option mise en surbrillance (-1 si aucune).

        Retourne
        --------
        None
        """
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(WINDOW_CX - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == highlight else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    def _draw_menu(self, model: GameModel) -> None:
        """Dessine le menu principal du jeu avec les options de navigation

        Paramètres
        --------
        model: GameModel
            Modèle du jeu
        """

        title_surf = self.font.render(TITLE_STR, True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(WINDOW_CX, 160)))

        options = [("JOUER (Enter)", GameState.CIRCUIT),
                   ("QUITTER (échap)", None)]
        self._draw_drop_list(model, options)

    def _draw_circuit(self, model: GameModel) -> None:
        """Dessine un menu pour choisir le circuit

        Parametres :
        ------------
        model: GameModel
        model du jeu
        """
        title_surf = self.font.render("Choose a circuit", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(WINDOW_CX,100)))

        options = [(CIRCUITS[i][0], GameState.RACING) for i in range(len(CIRCUITS))]
        self._draw_drop_list(model, options, model.selected_circuit)

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine la scène de course, incluant le circuit et la voiture

        Paramètres
        --------
        model: GameModel
            Modèle du jeu contenant le circuit et la voiture
        """

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        if model.circuit is None:
            return

        for car in model.cars:
            surf, rect = car.get_rotated_sprite()
            self.screen.blit(surf, rect)

        for i in range(len(model.cars)):
            label = f"J{i + 1} : {len(model.passed[i])}/{len(model.pointpassage)} CKS {model.laps[i]}/{model.ckt_laps} LAPS"
            text = self.font.render(label, True, PLAYER_COLORS[i])
            self.screen.blit(text, (10, 10 + i * 30))

    def _draw_pause(self, model: GameModel):
        """Dessine l'écran de pause superposé à la scène de course actuelle

        Paramètres
        --------
        model: GameModel
            Modèle du jeu contenant le circuit et la voiture
        """

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        if model.circuit is None:
            return

        title_surf = self.font.render("PAUSE", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(WINDOW_CX, 240)))

        for car in model.cars:
            surf, rect = car.get_rotated_sprite()
            self.screen.blit(surf, rect)
        self.screen.blit(surf, rect)
        options = [("Continuer (Entrée)", GameState.RACING),
                   ("Menu (échap)", GameState.CIRCUIT)]

        self._draw_drop_list(model, options)

    def _draw_race_info(self, model: GameModel) -> None:
        if model.winner is not None:
            banner = self.font.render(f"Joueur {model.winner + 1} VICTOIRE ! (Échap : retour au menu)",
                                        True, COLOR_ACCENT)
            self.screen.blit(banner, banner.get_rect(
                center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)))