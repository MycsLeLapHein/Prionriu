# Prionriu — Feuille de route

> Prionriu = ancien nom de Prigonrieux, « profond ruisseau ».
> Jeu médiéval en un seul fichier `index.html` (HTML/JS), hébergé sur GitHub. Assets générés avec Gemini / Nano Banana.
> Style visé : carte isométrique en tuiles (losanges), rivières, routes de terre, montagnes, château, bâtiments (voir `BasePrionriu.gif`).
> Mettre à jour les cases à chaque étape terminée.

## 1. Concept
- [x] Valider le genre : gestion / construction de royaume sur carte isométrique, au tour par tour ou temps réel doux
- [x] Définir la boucle de jeu (poser une tuile/bâtiment → produire → échanger → agrandir)
- [x] Définir les ressources (bois, blé, pierre, eau, or…) et leurs liens avec le thème rivière/moulin
- [x] Définir les conditions de victoire / progression (village → bourg → royaume)
- [x] Rédiger un mini document de design (1 page)

## 2. Direction artistique
- [x] Palette et style (d'après le GIF et l'emblème) — voir ART.md
- [x] Retravailler l'emblème du royaume (logo) — assets/ui/embleme.png ; écran titre à faire
- [x] Liste des assets nécessaires (tuiles, bâtiments, ressources, UI) — ART.md
- [x] Rédiger les prompts Gemini / Nano Banana, avec cohérence de style — ART.md
- [ ] Générer et trier les premiers assets (fait : emblème, tuiles terrain ; reste rivière, bâtiments, ressources, UI)
- [ ] Détourage / découpe en sprites, dossier `assets/` (fait : terrain)

## 3. Prototype technique
- [ ] Structure du dépôt (`index.html`, `assets/`, `src/` si besoin)
- [ ] Rendu d'une carte isométrique (grille de losanges)
- [ ] Caméra : déplacement, zoom
- [ ] Sélection de tuile (souris / tactile)
- [ ] Carte de test avec terrain, rivière, forêt, montagne
- [ ] Publication via GitHub Pages (jeu jouable en ligne)

## 4. Gameplay de base
- [ ] Construire un bâtiment sur une tuile
- [ ] Ressources et production (champs, moulin sur rivière, scierie…)
- [ ] Interface : barre de ressources, menu de construction
- [ ] Routes et commerce entre villages
- [ ] Cycle de jeu (tours ou temps) et sauvegarde locale

## 5. Contenu
- [ ] Génération procédurale de carte (rivières, forêts, champs)
- [ ] Plusieurs types de bâtiments et d'unités/habitants
- [ ] Événements, quêtes, objectifs
- [ ] Progression village → royaume

## 6. Finition
- [ ] Sons et musique
- [ ] Écran titre, tutoriel, options
- [ ] Équilibrage et tests
- [ ] Compatibilité mobile
- [ ] Version 1.0 publiée
