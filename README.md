

1. Répartition des tâches :
- [X] Navigation et retour au menu, pause (JSS)
- [X] Avancer/Tourner, Dynamiques 2nd ordre (accéleration), Commandes Z, Q, S, D (elane)
- [X] Dérapage basique paramétrable traction/adhérence (elane/JSS)
- [~] Dérapage variable par terrain (route, terre, glace, herbe, vide) (JSS/elane)
- [ ] (Optionnel) Murs? Obstacles?
- [~] Points de passages (checkpoints obligatoires) et Points principal de tour (elane)
- [~] Cases Boost (Riadh)
- [ ] Blocs objets
- [~] Joueur 1: Objets et utiliser un objet (Espace), Affichage en main et actifs (elane)
- [X] Joueur 2: Haut, Gauche, Bas, Droite, Entrée (elane)
- [X] Cases Départs 1 et 2 (elane)
- [X] Sélection circuit (JSS)
- [X] Affichage voiture (elane)

2. Planning :
3. Python version : 3.14

4. Utilisation des outils IA :
   Rédaction des Docstring
   Demande des commandes pour créer et activer un environnement virtuel de python.
   Demande pour les structures à employer


## Installation

1. Installer git et python
### Debian / Ubuntu (apt)
   ```sudo apt install git python3 python3-pip python3-venv```
### Basé sur Arch (pacman/yay)
   ```sudo pacman -S git python python-pip python-virtualenv```
### Windows
   Voir [https://www.python.org/downloads/](https://www.python.org/downloads/) et [https://git-scm.com/install/windows](https://git-scm.com/install/windows)

2. Cloner le dépôt
   ```git clone https://github.com/JeSuisSurGithub/UM4RBT11-Projet```

3. Mettre en place l'environnement
   ```python3 -m venv venv```
   ```source venv/bin/activate``` (Linux)
   OU
   ```.venv\Scripts\activate.bat``` (Windows CMD)
   OU
   ```.venv\Scripts\Activate.ps1``` (Windows PowerShell)
   ```pip install -r requirements.txt```

4. Lancer
   ```cd src/marioo_kart```
   ```python3 main.py```