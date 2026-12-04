# Free Kart 2D

## Réalisation des tâches :

- [X] Pouvoir accélérer / freiner. (elane, JSSG, Riadh)
- [X] Pouvoir tourner. (elane, JSSG, Riadh)
- [X] Déclenchement automatique du dérapage lorsque les conditions sont réunies. (elane, JSSG, Riadh)
- [X] Dynamique réaliste de la voiture lorsqu’elle ne dérape pas. (elane, JSSG, Riadh)
- [X] Dynamique réaliste de la voiture lorsqu’elle dérape. (elane, JSSG, Riadh)
- [X] Route : traction élevée, difficile de déraper, frottements très importants en dérapage. (elane, JSSG)
- [X] Herbe : traction moyenne, facile de déraper, frottements importants en dérapage. (elane, Riadh)
- [X] Terre : traction moyenne, très facile de déraper, frottements intermédiaires en dérapage. (Riadh)
- [X] Glace : faible traction, difficile de ne pas déraper, presque aucun frottement en dérapage. (elane, JSSG)
- [X] Vide : lorsque les voitures passent sur un bloc de vide, elles sont téléportées à leur dernier point de passage, avec une vitesse nulle. L’extérieur de la carte est considéré comme du vide. (JSSG, Riadh)
- [X] Points de passage. (elane, JSSG)
- [X] Lignes d’arrivée. (elane, JSSG)
- [X] Boosts. (Riadh, JSSG)
- [X] Blocs de départ. (elane, JSSG)
- [X] Afficher le circuit. ()
- [X] Afficher les voitures. (elane)
- [X] Afficher les objets et les effets des objets. (Effet boost clinotage, JSSG)
- [X] Menu de navigation. (JSSG)
- [X] Critère: Qualité de l’interface graphique (elane, JSSG)
- [X] Critère: Dynamique des voitures (accélérer, freiner, tourner, mécanismes de dérapage) (elane, Riadh, JSSG)
- [X] Critère: Blocs (bloc de départ, points de passage, boosts, ligne d’arrivée) (elane, Riadh, JSSG)
- [X] Critère: Terrains (route, herbe, terre, glace, vide) (elane, Riadh, JSSG)
- [X] Critère: Impression générale (le jeu est-il agréable et facile à prendre en main) (Riadh)

## Utilisation des outils IA :
- Pour écrire du code
- Pour le débogage
- Pour écrire des commentaires et des docstrings

## Installation

## 1. Installer git et python
### Debian / Ubuntu (apt)
   ```sudo apt install git python3 python3-pip python3-venv```
### Basé sur Arch (pacman/yay)
   ```sudo pacman -S git python python-pip python-virtualenv```
### Windows
   Voir [https://www.python.org/downloads/](https://www.python.org/downloads/) et [https://git-scm.com/install/windows](https://git-scm.com/install/windows)

## 2. Cloner le dépôt
   ```git clone https://github.com/JeSuisSurGithub/UM4RBT11-Projet```

## 3. Mettre en place l'environnement
### a. Créer l'environnement
   ```python3 -m venv venv```

### b. Activer l'environnement

   ```source venv/bin/activate``` (Linux)
   OU <br>
   ```.venv\Scripts\activate.bat``` (Windows CMD)
   OU <br>
   ```.venv\Scripts\Activate.ps1``` (Windows PowerShell)

### c. Installer les dépendances
   ```pip install -r requirements.txt```

## 4. Lancer (refaire 3a à chaque fois que vous fermez le terminal)
   ```cd src/marioo_kart```
   <br>
   ```python3 main.py```