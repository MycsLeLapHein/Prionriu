# Prionriu — Feuille de route

> Prionriu = ancien nom de Prigonrieux, « profond ruisseau ».
> Jeu médiéval en un seul fichier `index.html` (HTML/JS), hébergé sur GitHub. Assets générés avec Gemini / Nano Banana.
> Style visé : carte isométrique en tuiles (losanges), rivières, routes de terre, montagnes, château, bâtiments (voir `BasePrionriu.gif`).
> Mettre à jour les cases à chaque étape terminée.
> **Consigne : tout fil qui livre une nouveauté met aussi à jour `README.md` (fonctionnalités, commandes, structure, crédits).**

## 1. Concept
- [x] Valider le genre : gestion / construction de royaume sur carte isométrique, au tour par tour ou temps réel doux
- [x] Définir la boucle de jeu (poser une tuile/bâtiment → produire → échanger → agrandir)
- [x] Définir les ressources (bois, blé, pierre, eau, or…) et leurs liens avec le thème rivière/moulin
- [x] Définir les conditions de victoire / progression (village → bourg → royaume)
- [x] Rédiger un mini document de design (1 page)

## 2. Direction artistique
- [x] Palette et style (d'après le GIF et l'emblème) — voir ART.md
- [x] Retravailler l'emblème du royaume (logo) — assets/ui/embleme.png
- [x] Liste des assets nécessaires (tuiles, bâtiments, ressources, UI) — ART.md
- [x] Rédiger les prompts Gemini / Nano Banana, avec cohérence de style — ART.md
- [x] Générer et trier les premiers assets (emblème, terrain, rivière, bâtiments, icônes, UI, fond d'écran titre)
- [x] Détourage / découpe en sprites, dossier `assets/`

## 3. Prototype technique
- [x] Structure du dépôt (`index.html`, `assets/`, `src/` si besoin)
- [x] Rendu d'une carte isométrique (grille de losanges)
- [x] Caméra : déplacement, zoom
- [x] Sélection de tuile (souris / tactile)
- [x] Carte de test avec terrain, rivière, chemins, pont (forêt/montagne : à ajouter quand les sprites existeront)
- [ ] Publication via GitHub Pages (jeu jouable en ligne)

## 4. Gameplay de base
- [x] Construire un bâtiment sur une tuile
- [x] Ressources et production (champs, moulin sur rivière, scierie…)
- [x] Interface : barre de ressources, menu de construction
- [x] Routes (+25 % de production) et échange au marché
- [x] Cycle de jeu (tours ou temps) et sauvegarde locale

## 5. Contenu
- [x] Saisons, date et heure réelles + jour/nuit : fait (v1, teintes en code ; sprites saisonniers à venir)
- [ ] Génération procédurale de carte (rivières, forêts, champs)
- [ ] Plusieurs types de bâtiments et d'unités/habitants
- [x] Quêtes de départ (13 quêtes en chaîne, récompenses, déblocage des bâtiments) et château niveau 1 présent dès le début
- [ ] Événements, autres quêtes (saisonnières, eau, royaume)
- [x] 2e village (Gué-Clair) et commerce : comptoir, caravanes, contrats, relation niveaux 1-4, 4 quêtes (v1, sprite du comptoir provisoire = entrepôt)
- [x] Niveaux de bâtiments (1-3) avec quêtes d'amélioration
- [ ] Progression village → royaume

## 6. Finition
- [x] Sons et musique (v1, générés par code)
- [ ] Écran titre, tutoriel, options
- [ ] Équilibrage et tests
- [ ] Compatibilité mobile
- [ ] Version 1.0 publiée
