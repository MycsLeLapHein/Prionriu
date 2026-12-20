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
