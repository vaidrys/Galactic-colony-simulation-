# Galactic Colony Simulation

Simulation de gestion de colonie spatiale (inspirée d'un projet personnel).

## Versions

### v1 — Version console originale (script brut)
- Simulation très basique
- Énormément de classes dupliquées (RandomEventSystem1 à 100, analytics_module_1 à 100)
- Pas d'interface graphique

→ Dossier : [`v1_original/`](./v1_original)

Fichier principal : [`galactic_colony_simulation_v1.py`](./v1_original/galactic_colony_simulation_v1.py)

### v2 — Version graphique avec Pygame
- Interface "espace" stylée
- Gestion de population (adultes + enfants)
- Ressources : nourriture, eau, énergie, matériaux
- Statistiques : santé, moral, énergie
- Événements aléatoires variés
- Boutons d'action (repos, nourrir, reproduire, fusée, etc.)
- Limite de population liée aux dômes

→ Dossier : [`v2_pygame/`](./v2_pygame)

Fichier principal : [`galactic_colony_simulation_v2.py`](./v2_pygame/galactic_colony_simulation_v2.py)

## Installation

```bash
# Cloner le dépôt
git clone https://github.com/ton-pseudo/galactic-colony-simulation.git
cd galactic-colony-simulation

# Installer les dépendances (uniquement pour v2)
pip install -r requirements.txt