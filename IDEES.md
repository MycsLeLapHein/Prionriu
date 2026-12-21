# Prionriu — Feuille d'idées

Feuille partagée entre Mycs et Claude. On y ajoute les idées au fil des discussions.
**Statuts :** 🔍 à étudier · ✅ validée · 🛠️ faite

---

## Gameplay

### 1. Saisons 🛠️ (faite : teintes, particules, production ; sprites dédiés à venir)
Cycle de 4 saisons, chacune avec son décor et ses effets.

| Saison | Décor | Effets sur la production |
|---|---|---|
| 🌱 Printemps | Herbe vert tendre, arbres en fleurs, rivière haute (fonte des neiges) | Semis : champs +10 %, moulins +20 % (eau abondante) |
| ☀️ Été | Herbe dorée, feuillage dense, rivière calme | Récolte du blé x1,5 ; pêche normale ; risque de sécheresse (moulins −20 %) |
| 🍂 Automne | Feuillage orange/roux, champs moissonnés, brume | Récolte de pointe, bois +10 % ; stocker avant l'hiver |
| ❄️ Hiver | Neige, arbres nus, rivière gelée (traversable, moulins à l'arrêt) | Champs à l'arrêt, moulins bloqués, bois/chauffage consommé ; pêche sur glace |

Pistes de rendu : teinte par saison appliquée aux tuiles d'herbe/arbres/champs (filtre ou variantes de tuiles), flocons/feuilles/pétales en particules, tuile « rivière gelée ».
Effet de jeu : les ressources saisonnières obligent à anticiper (stock de blé pour l'hiver).

### 1b. Améliorer les bâtiments (niveaux) 🛠️ (v1 faite : niveaux 1-3 sur les bâtiments producteurs, maison, entrepôt ; sprites dédiés par niveau à venir)
Chaque bâtiment peut monter de niveau (ex. 1 à 3 ou 5) contre des ressources : production plus élevée à chaque niveau (ex. +50 % par niveau), nouveau sprite plus grand/soigné, capacité de stockage ou nombre de villageois en hausse. Coût croissant, niveau limité par le rang du royaume (village, bourg, royaume) pour garder la progression. Lien avec les quêtes (« Monter un moulin au niveau 3 »).

### 0. ⭐ PRIORITÉ N°1 : brume d'exploration en nuages/fumée ✅ (faite : fumée pixel-art permanente `assets/brume/fumee.png` + dissipation en 4 images `assets/brume/dissipation.png` au déblocage ; idées restantes : variantes par saison, boucle animée)
**À faire en tout premier (« absolument »)** : l'asset actuel de la brume (PR 69) n'est pas beau. Le remplacer par des nuages/de la fumée permanente sur chaque case à débloquer, qui se dissipe en fumée quand on clique pour la débloquer.
- Permanent : nuage/fumée épais qui ondule doucement (boucle animée 4-8 images), variantes pour éviter la répétition, bords qui se fondent avec les cases voisines.
- Au clic : animation de dissipation (la fumée se disperse en volutes, 6-10 images) puis la case apparaît.
- Asset à générer avec Gemini / Nano Banana : écrire le prompt dans `art/PROMPTS_*.md`, détourer (fond transparent), puis intégrer en remplacement de la brume actuelle (repli sur l'actuelle si le sprite manque).
- Variante par saison possible (plus claire l'été, grise l'hiver) et par type de case (bord ou intérieur).

### 1c. Exploration par brume ✅ (faite : variante A+B du GIF — on débloque case par case en cliquant ; coût bois+or croissant avec la distance ; zone révélée sauvegardée ; quêtes « explorer X tuiles » et événements cachés à venir)
On démarre avec le château seul ; le reste de la carte est caché. On dépense des ressources pour révéler la carte tuile par tuile, et on ne peut construire que sur les zones révélées : la carte s'agrandit progressivement. Deux variantes :
- **A. Brume** : tuiles voilées par une brume (on devine le relief), qui se lève quand on paie. Coût croissant avec la distance au château, ressources de départ suffisantes pour les premières tuiles.
- **B. Noir** : tout est noir ; on pose une tuile (ex. un chemin) à côté d'une zone déjà révélée, ce qui débloque la tuile et ses voisines.
Idées liées : découverte de bois, rivières, sources en révélant ; événements/trésors cachés ; quêtes « explorer X tuiles » ; la brume peut aussi suivre la saison (plus épaisse l'hiver). Technique : tableau d'état par tuile (caché/brume/révélé), sauvegardé en local, dessin d'un voile par-dessus les tuiles cachées.

### 2. Heure et date en jeu 🛠️ (affichage + jour/nuit faits ; lanternes à venir) — calendrier réel choisi (2026-12-20)
**Décision : option E, calendrier réel** (vraie date, vraies saisons ; production/construction restent en temps de jeu normal).
Un calendrier du jeu (jour, mois, année) + cycle jour/nuit (lumière qui s'assombrit, lanternes aux fenêtres la nuit).
Durée d'un jour en temps réel, 3 options :

- **A. Rapide** : 1 jour = 20 s → année ≈ 40 min. Trop rapide pour un joueur assidu.
- **B. Moyen** : 1 jour = 1 min → année ≈ 2 h.
- **C. Lent** : 1 jour = 4 min → année ≈ 6 h.
- **D. Longue durée (idée de Mycs)** : une année de jeu ≈ 1 mois et demi réel (≈ 1 jour de jeu par heure réelle, le temps avance même jeu fermé). Campagne très longue.
- **E. Calendrier réel (idée de Mycs)** : la saison et la date du jeu = celles du vrai monde (Noël en jeu = vrai Noël, neige l'hiver réel). Plus immersif, fêtes aux vraies dates ; cadence lente imposée, donc il faut un jeu très long (beaucoup de contenu) et des moyens d'occuper les joueurs assidus (construction, quêtes, commerce) sans dépendre des saisons.

Recommandation : **E** (ou **D** si on veut aussi voir les 4 saisons plus vite), à condition de décorréler le rythme du jeu du calendrier : production/construction en temps de jeu normal, le calendrier ne change que le décor, les fêtes et des bonus saisonniers. Variante : option « avancer le temps » désactivable pour tester.

Affichage : date en haut (« 12 Messidor, An 3 ») + icône de saison + horloge soleil/lune. Pause = temps arrêté (cohérent avec le « temps réel doux »). Option : bouton vitesse x1 / x2 / x4.
Nuit : assombrissement + fenêtres allumées ; pas de pénalité au début (juste ambiance).

---

## Thème « ruisseau profond »

### 3. Pêche 🔍
Cabane de pêcheur sur la berge → poisson (nourriture + échange). Saisons : saumon qui remonte au printemps/automne, pêche sur glace l'hiver. Améliorations : filets, barque.

### 4. Crues 🔍
Au printemps (fonte) ou après de fortes pluies, la rivière déborde : tuiles de berge inondées temporairement. Risque pour les champs/bâtiments proches, bonus : limon qui fertilise (+ blé l'année suivante). Parade : digues, ponts surélevés, ne pas construire en zone inondable.

### 5. Moulins 🔍
Moulin à eau : vitesse liée au débit (crue = + vite, gel/sécheresse = à l'arrêt). Variantes : moulin à farine, scierie à eau, forge à marteau hydraulique. Roue animée.

### 6. Sources, ponts et gués 🔍
Sources à découvrir (bonus de village), ponts à construire pour relier les rives, gués utilisables en été seulement.

---

## Visuel / Ambiance

### 7. Météo 🔍
Pluie (rivière monte, champs +), brouillard matinal sur l'eau, orage rare. Lié aux saisons.

### 8. Jour/nuit visuel 🛠️ (voile de lumière selon l'heure réelle)
Dégradé de lumière aube/jour/crépuscule/nuit, lanternes, reflets sur l'eau (voir idée 2).

### 9b. Monde vivant ✅ (v1 faite, sprites remplaçables via assets/vie, prompts dans art/PROMPTS_SPRITES.md : villageois, porteurs, canards, lapins, renards, papillons, oiseaux, fumée ; reste libellules, poissons, traces de pas, sprites Nano Banana)
Donner de la vie à la carte, en 2D (petits sprites animés qui se déplacent, pas besoin de 3D).
- **Villageois** : 1 à 2 par bâtiment habité/producteur (paysan au champ, meunier au moulin, pêcheur à la berge), qui marchent sur les chemins. Plafond global (ex. 30-40 à l'écran) et affichage seulement dans la zone visible pour garder de bonnes performances ; à haut niveau, on réduit à 1 par bâtiment ou on regroupe.
- **Été** : papillons, oiseaux, libellules près de l'eau.
- **Ruisseau** : canards (et poissons qui sautent), tous les mois sauf gel.
- **Automne** : feuilles qui tombent, oiseaux migrateurs, brume.
- **Hiver** : lapin, renard, corbeaux dans la neige, traces de pas, flocons, fumée des cheminées (la scène bouge au lieu d'être figée).
- **Partout** : vent dans les arbres, roue du moulin qui tourne, fumée, lumières la nuit.
Technique : sprites animés (2-4 images) générés avec Gemini / Nano Banana, déplacement simple point à point, désactivable dans les options (mobile).

### 9c. Bâtiments en travaux (chantier) par saison 🔍
Les améliorations ont un temps de chantier ; pour l'instant seul un 🔨 est affiché. Créer des visuels de chantier : échafaudage de bois, pierres et planches empilées, ouvriers/outils, bâtiment à moitié monté, avec une barre de progression. Déclinés par saison (neige sur l'échafaudage l'hiver, feuilles en automne, herbe verte au printemps/été) pour rester cohérents avec le décor. Variantes : chantier de construction (nouveau bâtiment) et chantier d'amélioration (niveau supérieur). Assets générés avec Gemini / Nano Banana, 4 saisons x 1 ou 2 tailles de chantier ; sinon une version unique teintée en code.

### 9. Sons et musique 🔍
Ambiance sonore : ruisseau, oiseaux au printemps, grillons l'été, vent l'automne, silence neigeux l'hiver.

### 9d. Musiques par saison, jour et nuit 🔍
Une musique médiévale douce pour chaque saison (4) avec une version jour et une version nuit (8 pistes en tout) : printemps léger (flûte), été chaleureux (luth), automne mélancolique (violon), hiver calme (harpe, cloches). La musique change avec le calendrier réel et l'heure du jeu, en fondu enchaîné (crossfade) pour éviter les coupures. Boucles courtes à faible poids pour le web, démarrage après un premier clic (règle des navigateurs), options volume musique/effets séparés et coupure. Pistes générées avec un outil de musique IA (à choisir) ou libres de droits.

---

## Contenu / Quêtes

### 10. Fêtes et événements saisonniers 🔍
Fête des semailles (printemps), fête des moissons (automne), marché de Noël/solstice (hiver) : mini-quêtes à récompenses.

### 11. Quêtes liées à l'eau 🔍
« Bâtir un second moulin », « Survivre à une crue sans perte », « Pêcher 50 poissons en hiver ».

---

### 14. Château évolutif : sprites des niveaux supérieurs 🔍
Le château existe en **niveau 1** dès le début (2×2 tuiles, `CHATEAU` dans `index.html`). Il faudra des sprites pour les niveaux 2, 3, etc. (même emprise 2×2, mêmes 4 saisons + nuit, base losange 504 px, bords transparents). Pour brancher un niveau : ajouter `{niv:2,spr:"chateau2",loge:…}` dans `CHATEAU` et déposer `chateau2.png` (assets/batiments + assets/saisons/*). Ébauche des prompts Nano Banana (à partir du château niveau 1 donné en référence, même style pixel-art, même point de vue isométrique) :
- **Niveau 2 — Forteresse** : « Le même château, agrandi : remparts plus hauts, deux tours supplémentaires, grande salle avec toit d'ardoise, herses et bannières plus nombreuses, cour pavée avec puits. »
- **Niveau 3 — Citadelle** : « Le même château devenu citadelle : double enceinte, donjon central plus haut avec drapeau royal, chemin de ronde en pierre, douves alimentées par le ruisseau, pont-levis. »
- **Niveau 4 — Palais royal** : « Le même château transformé en palais de royaume : façades blanches, toits dorés et bleus, jardins en terrasses, fontaines, étendards de l'emblème du royaume. »
Chaque niveau sera débloqué par une quête et augmentera le logement et un bonus du royaume. Statut : à étudier, **assets à faire plus tard**.

---

## Technique

### 12. Horloge de jeu 🛠️ (basée sur la date réelle)
Compteur de ticks unique (date = fonction du tick), sauvegardé en local, pausable, vitesse réglable. Base pour saisons, jour/nuit, météo, fêtes.

### 13. Variantes de tuiles par saison 🛠️ en partie (sprites hiver : arbres, rochers, sol, rivière gelée, moulin, pêcheur, maison, ferme, champ ; automne/printemps : arbres, herbe, champ ; reste : bâtiments de nuit, automne/printemps, autres bâtiments d'hiver)
Décliner les tuiles avec Gemini / Nano Banana (4 palettes) ou teinter en code pour limiter le nombre d'assets.

### 15. Chaînes de production (transformation) 🔍
Passer par toutes les étapes de fabrication pour obtenir un produit final. Exemple : pêche → atelier (transformer/préparer le poisson) → cuisine (cuire le poisson). La cuisine sert aussi à faire du pain avec blé (farine du moulin) + eau. Principes : chaque bâtiment de transformation consomme une ressource et en produit une autre, les produits finis valent plus (échange, quêtes, faim/bonheur des villageois), les villageois portent la ressource d'un bâtiment à l'autre. Autres chaînes possibles : bois → scierie → planches → menuiserie ; pierre → tailleur ; laine → tissage. Besoin : nouveaux bâtiments (atelier, cuisine/boulangerie), nouvelles icônes de ressources, affichage du flux dans l'interface.

### 16. Interface entièrement verte 🔍
Refaire l'interface (barres, boutons, panneaux, menus) dans une charte verte cohérente avec le thème ruisseau/nature. Garder lisibilité et contraste (texte clair sur vert foncé), variantes d'états (survol, actif, désactivé). Éléments à regénérer avec Gemini / Nano Banana ou à styler en code ; à décliner selon la saison en option.

### 17. Infos sur les bâtiments 🔍
Fiche d'information au clic sur un bâtiment : nom, niveau, ce qu'il produit et consomme, production par heure, bonus (route, saison, rivière), nombre de villageois, état (chantier, arrêt), coût et gain de la prochaine amélioration. Infobulle courte au survol, fiche détaillée au clic. Ajouter les infos au fur et à mesure selon les besoins.

---

*Journal : 2026-12-20 — création de la feuille (saisons, date/heure, thème ruisseau).*

*Journal : 2026-12-20 — saisons réelles (teintes en code, neige/feuilles/pétales, effets : blé, moulin, pêche, scierie), date/heure réelles, jour/nuit, boutons debug Saison/Heure.*

*Journal : 2026-12-20 — sprites saisonniers branchés (assets/saisons/, tools/decoupe_saisons.py) ; teinte automatique en secours.*

*Journal : 2026-12-20 — bâtiments saisonniers (hiver/automne/printemps) et de nuit (fenêtres allumées) branchés ; château, chapelle, tour, puits, moulin à vent prêts pour plus tard.*

*Journal : 2026-12-20 — saisons météorologiques (hiver = déc.–fév.), plafond de stock 500 (+300 par entrepôt, `G.capBonus` pour les quêtes), sentier de raccordement bâtiment → chemin, moulin/pêcheur retournés vers l'eau voisine.*

*Journal : 2026-12-20 — château niveau 1 dès le départ (2×2, évolutif), 13 quêtes en chaîne avec récompenses et déblocage des bâtiments, journal de quêtes.*

*Journal : 2026-12-20 — commerce v1 : village voisin Gué-Clair (données dans `VILLAGES`), comptoir (sprite provisoire = entrepôt, à illustrer), caravanes à contrats, relation par niveaux, chemin au comptoir = voyage −33 %, 4 nouvelles quêtes (comptoir, caravane, amitié, négociant). À étudier : d'autres villages, carte du royaume, sprite de village voisin.*

*Journal : 2026-12-20 (nuit) — niveaux de bâtiments : bouton Améliorer (production ×1/×1,5/×2, maison +2 logements, entrepôt +150), niv. 2 dès 15 habitants, niv. 3 dès 30, pastille « II/III » sur la carte, 2 quêtes (Un bâtiment amélioré, Maître bâtisseur), sauvegardes anciennes compatibles. Fin des 404 des sprites de vie.*

*Journal : 2026-12-20 (nuit) — sons et musique générés par code (Web Audio) : ruisseau, vent selon la saison, oiseaux de jour (printemps/été), grillons (été, nuit), luth doux en mode dorien, bruitages (pose, amélioration, quête). Bouton 🔊 et touche M, choix mémorisé.*

*Journal : 2026-12-20 (nuit) — mobile : journal des quêtes placé sous l'en-tête sur petit écran ; astuce de contrôles affichée une seule fois au premier lancement. Reste à faire (finition) : écran titre en jeu, tutoriel guidé, équilibrage.*
