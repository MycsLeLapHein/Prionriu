# Prionriu — Direction artistique (v0.1)

Références : `BasePrionriu.gif` (tuiles losanges ocre/olive, rivière bleue, brouillard sombre, chemin de terre) et l'emblème (château de pierre, toits orange, moulin à eau, pont, blé, écu vert + or + fleur de lys).

## Style
- **Isométrique en losanges**, ratio 2:1 (tuile 128×64 px, hauteur de relief en plus). Vue de dessus à ~30°, lumière venant du **haut-gauche** (ombres douces vers le bas-droite).
- **Pixel-art chaleureux** : pixels lisibles, contours fins brun foncé (jamais noir pur), ombrage en 3 teintes par matière, pas de dégradés photo.
- Ambiance : campagne médiévale douce, golden hour, eau cristalline. Brouillard sombre (#14110A) sur les zones non explorées.
- Fond **transparent** pour tout sprite (ou fond uni vert vif #00FF00 à détourer).

## Palette
| Usage | Couleur |
|---|---|
| Herbe claire / olive | #A99947 · #8A8245 · #939145 |
| Herbe ombre | #6B6A38 · #4E4A24 |
| Terre / chemin | #CBB378 · #A8895A · #685A38 |
| Terre sombre (falaise) | #373115 · #2B2412 |
| Pierre | #BFB59C · #8F866F · #5C5646 |
| Toit orange | #C9622B · #A24A20 · #7A3818 |
| Bois | #8A5A32 · #5E3B20 |
| Eau (ruisseau) | #3FA6D9 · #2A7FB5 · #A9E3F5 (écume) |
| Forêt | #3F7D2E · #2D5E22 · #1E4318 |
| Blé | #E3B93C · #C28F1E |
| Or UI / titres | #F2C230 · #B8860B |
| Vert UI profond | #1F4D1F · #123012 |
| Rouge bannière | #C0272D |
| Fond sombre | #14110A |

## Liste d'assets
**Tuiles terrain (128×64)** : herbe (3 variantes), herbe fleurie, terre/chemin (droit, coude, croix, T), champ vide, falaise/bord de carte, brouillard.
**Rivière** : droit (2 axes), coude (4), source, embouchure/lac, pont de pierre, gué.
**Nature** : forêt (arbre seul, bosquet), rocher, montagne, mine/carrière (pierre).
**Bâtiments (≈128×128 à 128×192)** : maison, ferme + champ de blé, **moulin à eau**, moulin à vent, **cabane de pêcheur + ponton**, scierie, carrière, marché, entrepôt, puits, église/chapelle, château, tour de guet.
**Ressources (icônes 32×32)** : bois, blé, pierre, or, farine, poisson, population.
**UI** : cadre de panneau, boutons (normal/survol/appui), barre de ressources, icônes de menu construction, quête (parchemin), curseur de sélection de tuile, flèches.
**Emblème** : logo PRIONRIU (fond transparent) et écran titre.

## Prompts (Gemini / Nano Banana)
**Préfixe de style — à coller avant chaque prompt** (cohérence) :
> Isometric pixel art game asset, 2:1 diamond isometric view, warm medieval countryside, soft golden-hour light from the top-left, thin dark-brown outlines (no pure black), 3-tone shading, limited warm palette (olive greens #A99947, ochre dirt #CBB378, orange roofs #C9622B, stone #BFB59C, clear blue water #3FA6D9), crisp pixels, no text, no watermark, plain bright green #00FF00 background.

1. **Emblème retravaillé** (joindre l'image d'emblème en référence) : « Redraw this emblem as a clean logo: floating island with castle, river, stone bridge, water mill, windmill, wheat field, market stall; golden title banner "PRIONRIU" on a deep green shield with fleur-de-lis. Keep composition, remove the dark green background (transparent / flat green #00FF00), sharper edges, slightly pixel-art stylised, 2048×2048. »
2. **Écran titre** : « Wide 16:9 title screen background, the floating island of Prionriu seen from afar above misty hills and a river, sunrise, space at the top for the logo, painterly pixel-art style. »
3. **Planche de tuiles terrain** : « Sprite sheet 4×3 of isometric diamond ground tiles 128×64 on a grid: plain grass ×3, flowered grass, dirt path straight (two axes), path corner, path crossing, empty farm field, cliff edge tile, fog tile. Seamless edges, identical diamond shape. »
4. **Planche rivière** : « Sprite sheet of isometric river tiles 128×64, clear blue water with white foam edges and grass banks: straight (two axes), four corners, source, small lake, ford. Edges must connect between tiles. »
5. **Pont de pierre** : « Isometric stone arch bridge over a river, one tile, 128×128, mossy stones, two orientations side by side. »
6. **Arbres et rochers** : « Sprite sheet of isometric nature props: single oak tree ×3 sizes, pine, small forest cluster, boulder, rock pile, mountain with snowless grey peak (2 tiles). »
7. **Moulin à eau** : « Isometric water mill built on a river bank, stone ground floor, timber upper floor, orange tile roof, large wooden wheel turning in the water, 128×160. Also the wheel alone on a separate frame for animation (4 frames). »
8. **Pêcheur** : « Isometric fisherman's hut with wooden jetty over a stream, nets drying, small boat, barrels of fish, 128×128. »
9. **Maison / ferme / champ** : « Sprite sheet: half-timbered peasant house ×2 variants, farm with barn, wheat field tile (golden), vegetable plot. Orange roofs, isometric, 128×128 each. »
10. **Bâtiments de production** : « Sprite sheet: sawmill with log pile, stone quarry with crane, warehouse, market stall with red and blue striped awning, well, windmill. Isometric, same scale. »
11. **Château et édifices** : « Isometric stone castle with five towers, red fleur-de-lis banners, 256×256; chapel with bell tower; watchtower. »
12. **Icônes de ressources** : « Sprite sheet of 7 pixel-art icons 32×32 (upscaled ×8): log, wheat sheaf, stone block, gold coin, flour sack, fish, villager head. Thick outline, flat background. »
13. **UI** : « Medieval game UI kit, pixel art: ornate wooden panel with gold border, parchment quest scroll, 3 button states (normal, hover, pressed), top resource bar, tile selection diamond cursor. Deep green #1F4D1F and gold #F2C230 theme. »

## Conseils de génération
- Toujours joindre le **même** premier asset validé (ex. la planche de tuiles) comme image de référence pour garder le style.
- Générer par **planches**, puis découper (étape 6) ; refaire une planche entière plutôt que corriger un sprite.
- Déposer les fichiers triés dans `assets/<catégorie>/` (nom en minuscules, sans accents).

## Prompts nature (remplacent les placeholders dessinés en code)
Coller le préfixe de style ci-dessus, joindre une planche déjà validée en référence.

14. **Planche d'arbres et forêt** : « Sprite sheet of isometric forest props, each fitting ONE diamond tile 252×126 px (base centered): oak tree cluster ×3 variants, pine cluster ×3 variants, dense forest tile, young saplings tile (planted tree field), tree stump and cut logs tile. Same palette (forest greens #3F7D2E #2D5E22 #1E4318, bark #8A5A32), soft shadow bottom-right, transparent or #00FF00 background, 4×3 grid evenly spaced. »
15. **Planche de rochers et cailloux** : « Sprite sheet of isometric rock props, each fitting ONE diamond tile 252×126 px: large boulder cluster ×3 variants, grey rock outcrop, scattered pebbles / stone field tile (quarry field), small rubble pile, grey-stone mining spot. Stone palette #BFB59C #8F866F #5C5646, thin dark-brown outlines, soft shadow bottom-right, transparent or #00FF00 background, 4×2 grid. »

## Prompts saisons (sprites saisonniers)
Même préfixe de style, fond #00FF00, **même grille, même ordre et même taille de tuile (252×126) que la planche de référence jointe** (c'est ce qui permet de découper et remplacer sans retoucher le code). L'été utilise les sprites actuels. Ordre de priorité : 16 → 17 → 19 → 20 → 18 → 21 → 22 → 23.
Références : `art/nature_src/arbres_planche.jpg`, `art/nature_src/rochers_planche.jpg`, `art/tuiles_planche.png`, `assets/terrain/planche_source.jpg`, `assets/riviere/planche_source.jpg`.

16. **Arbres d'hiver** (réf. arbres_planche.jpg) : « Same sprite sheet, same 4×3 grid, same layout and tile size as the reference, but in WINTER: oak trees completely bare (no leaves, dark branches with a little snow on them), pines keep their needles with snow on the branches, dense forest tile bare and snowy, saplings tile with snow, stumps and logs under snow. Snow-white ground patch under each tree, cool blue shadows. Keep the exact same silhouettes and positions. »
17. **Arbres d'automne** (réf. arbres_planche.jpg) : « Same sprite sheet, same grid and layout, but in AUTUMN: oaks with orange, red and golden leaves (#D9772B #B5431E #E3B93C), some fallen leaves on the ground, pines slightly darker green, dense forest in mixed autumn colors, saplings with yellow leaves. Same silhouettes. »
18. **Arbres de printemps** (réf. arbres_planche.jpg) : « Same sprite sheet, same grid, but in SPRING: oaks with fresh light green leaves and a few pink and white blossoms, pines with bright new growth, dense forest light green, saplings bright green, small flowers at the base. Same silhouettes. »
19. **Terrain d'hiver** (réf. assets/terrain/planche_source.jpg) : « Same ground tile sheet, same grid and diamond shape, but covered in snow: snowy grass ×3 variants (white with a few grass tufts), snowy flowered grass (frost, no flowers), dirt path straight (two axes), corner, crossing with packed snow and cart tracks, empty farm field under snow with furrows, cliff edge with snow on top. Seamless edges. »
20. **Rivière gelée** (réf. assets/riviere/planche_source.jpg) : « Same river sheet, same tiles and connections, but FROZEN: pale blue ice surface with white cracks and snow on the banks, straight (two axes), four corners, source, lake, stone bridge and ford with snow on top. Edges must connect exactly like the reference. »
21. **Rochers d'hiver** (réf. rochers_planche.jpg) : « Same rock sheet, same 4×2 grid, but with snow on top of the boulders, outcrop, pebble field, rubble pile and mining spot. Same silhouettes. »
22. **Champs de blé saisonniers** (réf. image du champ de blé actuel `assets/batiments/champ_ble.png`) : « Four versions of the same isometric wheat field tile 252×126, side by side: spring (green young sprouts in rows), summer (tall golden wheat, as the reference), autumn (harvested stubble with a few sheaves), winter (snow-covered furrows). Same footprint and furrow direction. »
23. **Herbe de printemps et d'automne** (réf. tuiles_planche.png) : « Grass tile sheet, same grid: spring grass (fresh light green with daisies) ×3, autumn grass (ochre and orange with fallen leaves) ×3, same diamond shape, seamless. »

Intégration : déposer les planches dans `art/saisons/`, découper en sprites `assets/<catégorie>/<nom>_<saison>.png` (hiver, automne, printemps) ; le code remplacera alors la teinte automatique saison par saison.

## Prompts bâtiments saisonniers
Bâtiments concernés : maison, ferme, moulin à eau, pêcheur, scierie, carrière, marché, entrepôt. Référence : les sprites actuels de `assets/batiments/` (joindre la planche ou les 3-4 sprites concernés). Même préfixe de style, fond #00FF00, **même silhouette, même taille et même point d'ancrage que l'original** (pour remplacer sans toucher au code). Ordre de priorité : 24 → 25 → 26 → 27.

24. **Bâtiments d'hiver** : « Redraw these exact buildings (same shapes, same size, same positions in the grid) in WINTER: thick snow on the roofs, icicles on the eaves, snow piled around the walls, smoke rising from chimneys, warm lit windows, mill wheel partly frozen with ice, fisherman's jetty and boat covered with snow, frost on the wood, log piles under snow. Cool blue shadows, orange tiles visible only at the roof edges. »
25. **Bâtiments de nuit (fenêtres éclairées)** : « Redraw these exact buildings (same shapes, size and positions) at NIGHT: windows and doors glowing warm orange-yellow (#F2C230), a lantern by the door, small warm light halo on the ground, walls and roofs slightly darker and bluish, chimney smoke. Transparent glow only close to the building, no dark background. » (Variante optionnelle : fournir seulement les calques de lumière sur fond #00FF00, à superposer au sprite normal.)
26. **Bâtiments d'automne** : « Same buildings, same silhouettes, in AUTUMN: roofs with a few fallen orange and red leaves, ivy turning red on the walls, pumpkins, hay bales and stacked firewood near the doors, wheat sheaves at the farm, orange leaves floating by the mill. »
27. **Bâtiments de printemps** : « Same buildings, same silhouettes, in SPRING: moss-green roof edges, flower boxes at the windows, climbing roses and blossoms on the walls, small flowers and fresh grass at the base, vegetable plot sprouting at the farm, clear fast water at the mill. »

Été : sprites actuels. Intégration : `assets/batiments/<nom>_hiver.png`, `_nuit.png`, `_automne.png`, `_printemps.png`.

## Prompts tuiles de chemin sans herbe (raccord porte → route)
Pour relier la porte d'un bâtiment à la route avec de vraies tuiles (au lieu du tracé en code). Joindre `assets/terrain/planche_source.jpg` en référence. Même préfixe de style, fond #00FF00, **même taille de tuile et même épaisseur de tranche que la planche de référence (losange 252 px de large)**, même palette de terre (#CBB378 #A8895A #685A38), mêmes lignes d'herbe aux bords que les tuiles de chemin existantes **uniquement sur les côtés non reliés** ; la surface du chemin est de la terre battue pleine, sans herbe au milieu.

28. **Chemin plein, version été** (1 planche 4×2) : « Same ground tile sheet, same grid and diamond tile size as the reference. Eight tiles of PURE packed dirt path with no grass on the path surface: 1) straight path running NW to SE edge to edge, full width of the tile; 2) straight path running NE to SW; 3) dead end: path enters from the NW edge and ends with a rounded end in the middle of the tile; 4) dead end entering from the NE edge; 5) corner joining the NW and SW edges; 6) corner joining the NW and NE edges; 7) short door connector: a narrow dirt strip (one third of the tile wide) from the NW edge to the center where a doorstep stone sits, grass on both sides; 8) same connector from the NE edge. Dirt has subtle cart tracks and pebbles, grass tufts only on the tile borders. »
29. **Mêmes huit tuiles, hiver** : « Same eight tiles, same layout and silhouettes, in WINTER: packed snow with brown mud tracks, snowy grass tufts on the borders, ice patches. »
30. **Mêmes huit tuiles, printemps** : « Same eight tiles in SPRING: darker damp dirt, bright green grass tufts and small flowers on the borders, a few puddles. »
31. **Mêmes huit tuiles, automne** : « Same eight tiles in AUTUMN: dirt covered with fallen orange and red leaves, ochre grass tufts on the borders. »

Intégration : `assets/terrain/` et `assets/saisons/<saison>/` (noms `chemin_plein_a`, `chemin_plein_b`, `chemin_bout_a`, `chemin_bout_b`, `chemin_angle_a`, `chemin_angle_b`, `chemin_porte_a`, `chemin_porte_b`).

32. **Tuile de chemin pleine (remplace 28-31)** : « Same ground tile sheet, same diamond tile size, same thin brown slab edge and same palette as the reference. Three tiles on a grid. Each tile's ENTIRE top surface is packed dirt path from corner to corner, edge to edge, with NO grass anywhere on the top surface and no grass tufts on the borders (clean straight edges, so it connects seamlessly to a neighbouring dirt tile): 1) plain dirt with faint cart tracks, 2) dirt with a few pebbles, 3) dirt with a small worn patch. Dirt colors #CBB378 #A8895A #685A38. Plain bright green #00FF00 background. » Versions : « same three tiles in WINTER: the whole surface is trampled snow with brown mud tracks » / « in AUTUMN: dirt with a few fallen leaves » / « in SPRING: damp darker dirt with a few puddles ». Intégration : `assets/saisons/<saison>/chemin_plein1..3.png` ; le code posera ces tuiles entre la porte et la route.

## Drapeau du château (blason de la commune)
À générer avec Nano Banana, avec le blason en référence (écu vert / bleu / blanc, trois croissants) et le sprite du château pour le style. Fond vert #00FF00, 3 images côte à côte (poses dans le vent) pour l'animation. À déposer dans `assets/batiments/drapeau_chateau.png`, puis superposer au sommet de la tour principale (toutes saisons).

Prompt : « Pixel art, isometric medieval game style (dark warm palette, same as the castle reference). A single small pennant flag on a thin wooden pole, flying in the wind, bearing faithfully the coat of arms in the reference image: a heater shield divided into blue top band with three white crescent moons, green sides forming a V, white lower tip. Swallow-tailed pennant, about 44×26 px in game scale, crisp 1-pixel dark outline. Show 3 images side by side, same flag in 3 different wave poses of the cloth (left, middle, right), identical pole, equal spacing, no other elements. Plain solid #00FF00 green background, no shadow, no text. »

## Orientation des bâtiments (limite de la vue)
La caméra isométrique ne montre que deux faces de chaque bâtiment : sud-est et sud-ouest (l'autre sens = sprite miroir). Une porte tournée vers le nord-est ou le nord-ouest serait cachée derrière le bâtiment, donc de nouveaux sprites « vus de dos » ne serviraient à rien. Solution en jeu : la porte choisit la face visible la plus proche de la route, et un petit chemin contourne le bâtiment jusqu'à la route.
