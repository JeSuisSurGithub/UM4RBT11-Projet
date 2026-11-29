

1. Répartition des tâches :

- [X] Pouvoir accélérer / freiner. (elane, JSSG, Riadh)
- [X] Pouvoir tourner. (elane, JSSG, Riadh)
- [X] Déclenchement automatique du dérapage lorsque les conditions sont réunies. (elane, JSSG, Riadh)
- [X] Dynamique réaliste de la voiture lorsqu’elle ne dérape pas. (elane, JSSG, Riadh)
- [X] Dynamique réaliste de la voiture lorsqu’elle dérape. (elane, JSSG, Riadh)
- [X] Route : traction élevée, difficile de déraper, frottements très importants en dérapage. (elane, JSSG)
- [-] Herbe : traction moyenne, facile de déraper, frottements importants en dérapage. (elane, Riadh)
- [-] Terre : traction moyenne, très facile de déraper, frottements intermédiaires en dérapage. (Riadh)
- [X] Glace : faible traction, difficile de ne pas déraper, presque aucun frottement en dérapage. (elane, JSSG)
- [-] Vide : lorsque les voitures passent sur un bloc de vide, elles sont téléportées à leur dernier point de passage, avec une vitesse nulle. L’extérieur de la carte est considéré comme du vide. (JSSG, Riadh)
- [X] Points de passage. (elane, JSSG)
- [X] Lignes d’arrivée. (elane, JSSG)
- [X] Boosts. (Riadh, JSSG)
- [X] Blocs de départ. (elane, JSSG)
- [X] Afficher le circuit. ()
- [X] Afficher les voitures. (elane)
- [-] Afficher les objets et les effets des objets. (Effet boost, )
- [X] Menu de navigation. (JSSG)

2. Planning :
3. Python version : 3.14

4. Utilisation des outils IA :
   Rédaction des Docstring
   Demande des commandes pour créer et activer un environnement virtuel de python.
   Demande pour les structures à employer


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
   ```python3 -m venv venv``` (Créer l'environnement)
   <br>
   ```source venv/bin/activate``` (Linux)
   OU <br>
   ```.venv\Scripts\activate.bat``` (Windows CMD)
   OU <br>
   ```.venv\Scripts\Activate.ps1``` (Windows PowerShell)
   ```pip install -r requirements.txt``` (Installer les dépendances)

## 4. Lancer
   ```cd src/marioo_kart```
   <br>
   ```python3 main.py```