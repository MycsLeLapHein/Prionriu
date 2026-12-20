# Prionriu — Document de design (v0.1)

> Prionriu = ancien nom de Prigonrieux, « profond ruisseau ». Un seul `index.html` (HTML/JS), hébergé sur GitHub.

## Genre
Gestion / construction de royaume sur carte isométrique (losanges), **temps réel doux** : le temps s'écoule, pause possible à tout moment. Style pixel-art sombre et chaleureux (voir `BasePrionriu.gif`).

## Boucle de jeu
Poser un bâtiment sur une tuile → il produit → on échange (routes, commerce entre villages) → on agrandit le territoire.

## Ressources
- Bois, blé, pierre, or.
- **Eau / ruisseaux** : le thème central. Moulin sur rivière (blé → farine) et **pêche de poissons de ruisseau** (nourriture, échange).
- Les rivières donnent des bonus : un bâtiment au bord de l'eau produit plus.

## Objectifs et progression
- Paliers : village → bourg → royaume (seuils de population, d'or, de bâtiments).
- **Quêtes** (axe principal) : chaque quête accomplie donne des récompenses (ressources, bâtiments ou tuiles débloqués, décorations).
- Pas de fin imposée : le joueur s'arrête quand il veut.

## Solo et durée
Solo. Jeu durable, façon longue campagne, sans pression de session. **Sauvegarde locale automatique** (localStorage) pour reprendre à tout moment.

## Hors périmètre pour l'instant
Combat, multijoueur, mobile en priorité (prévu en finition).
