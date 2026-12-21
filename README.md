# Prionriu

Jeu de gestion de royaume médiéval en isométrique, dans un seul fichier `index.html` (HTML/JS, sans installation).
Prionriu est l'ancien nom de Prigonrieux, « profond ruisseau » : eau, ruisseaux, moulins, villages, routes commerciales, forêts, champs, puis royaume.

**▶ Jouer : https://mycslelaphein.github.io/Prionriu/**

## Fonctionnalités actuelles
- Gestion en temps réel doux (pause possible) : poser un bâtiment, produire, échanger, agrandir.
- Ressources : bois, blé, pierre, or, farine (moulin sur le ruisseau) et pêche de poisson.
- Saisons, date et heure réelles, avec jour et nuit (le Noël du jeu est le vrai Noël).
- Niveaux de bâtiments (1 à 3) avec temps de chantier.
- Quêtes en chaîne, une seule active à la fois (la suivante apparaît après récupération de la récompense), avec récompenses et déblocage de bâtiments.
- 2e village (Gué-Clair) et commerce : comptoir, caravanes, contrats, relation.
- Monde vivant : villageois, porteurs, animaux, fumée des cheminées.
- Sons et musiques jour/nuit, ambiance selon la saison.
- Sauvegarde locale automatique dans le navigateur.

## Mises à jour (bandeau « Recharger le jeu »)
Le jeu vérifie `version.json` toutes les 60 s (sans cache). Si une nouvelle version est publiée, un bandeau apparaît en haut au milieu : « Mise à jour disponible — Recharger le jeu » (la partie est sauvegardée avant le rechargement).
La version se met à jour **toute seule** : le workflow `.github/workflows/version.yml` tamponne `version.json` et `const BUILD` dans `index.html` à chaque merge dans `main`. Rien à faire dans les PR (ne pas toucher à `BUILD` ni `version.json`). En local, `BUILD="dev"` désactive la vérification.

## Commandes
| Action | Commande |
|---|---|
| Déplacer la carte | glisser (souris ou doigt) |
| Zoom | molette, pincement, `+` / `-` |
| Pause / reprise | `Espace` |
| Pivoter la porte d'un bâtiment | `R` (ou clic droit / `Échap` : retour en auto) |
| Annuler la sélection | `Échap` |
| Couper / remettre le son | `M` |

## Lancer en local
Ouvrir `index.html` dans un navigateur. Si les images ne se chargent pas, servir le dossier :
`python3 -m http.server` puis http://localhost:8000.

## Structure du dépôt
- `index.html` : tout le jeu (rendu, logique, interface).
- `assets/` : images et sons (bâtiments, terrain, rivière, nature, saisons, icônes, UI, vie, musique).
- `art/` : prompts et documents de direction artistique (`ART.md`, `PROMPTS_SPRITES.md`) et sources.
- `tools/` : scripts de découpe et de préparation des sprites.
- `ROADMAP.md` : feuille de route, cases à cocher.
- `IDEES.md` : idées et leur statut (à étudier / validée / faite).
- `DESIGN.md` : document de design.

## Crédits
- Images et sprites : générés avec Gemini / Nano Banana.
- Musiques jour/nuit : générées avec Lyria.
- Les autres sons sont générés par code.


## Brume d'exploration
On démarre autour du château ; le reste est noir. Les cases voisines de la zone révélée sont recouvertes d'une fumée en pixel art : clique dessus pour les débloquer (bois + or, de plus en plus cher avec la distance). On ne construit que sur les cases révélées. Au déblocage, la fumée se dissipe en 4 images (`assets/brume/`). La zone révélée est sauvegardée.
