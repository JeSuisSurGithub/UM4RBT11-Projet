import pygame

#Dictionnaire de mappage des touches pour le joueur 1
PLAYER1_MAPPING = {
    pygame.K_z:      "accelerate",
    pygame.K_s:      "brake",
    pygame.K_q:      "left",
    pygame.K_d:      "right",
    # pygame.K_SPACE:  "use_item",
}

#Dictionnaire de mappage des touches pour le joueur 2
PLAYER2_MAPPING = {
    pygame.K_UP:     "accelerate",
    pygame.K_DOWN:   "brake",
    pygame.K_LEFT:   "left",
    pygame.K_RIGHT:  "right",
    # pygame.K_RETURN: "use_item",
}

class InputHandler:
    '''Classe responsable de la gestion des entrées utilisateur dans le jeu.
    Attributs :
        mappings (list) : Un dictionnaire par joueur (index 0 = joueur 1, index 1 = joueur 2),
            chacun associant des constantes de touches pygame à des chaînes d'action.

    Méthodes :
        get_inputs(player) -> dict : Retourne un dictionnaire d'actions et de leurs états booléens correspondants
            pour le joueur donné, en fonction des touches actuellement pressées.'''


    def __init__(self):
        '''Initialise l'InputHandler avec des associations de touches prédéfinies pour deux joueurs.
        Retourne :
            None'''
        self.mappings = [PLAYER1_MAPPING, PLAYER2_MAPPING]

    def get_inputs(self, player: int) -> dict:
        '''Retourne un dictionnaire d'actions et de leurs états booléens correspondants pour le joueur donné, en fonction des touches actuellement pressées.
        Paramètres :
            player (int) : L'index du joueur (0 pour le joueur 1, 1 pour le joueur 2).
        Retourne :
            dict : Un dictionnaire où les clés sont des chaînes d'action et les valeurs sont des booléens indiquant si l'action est actuellement active (True) ou non (False).
        '''
        mapping = self.mappings[player]
        keys = pygame.key.get_pressed()
        p = {action: False for action in mapping.values()}

        for key, action in mapping.items():
            if keys[key]:
                p[action] = True

        return p