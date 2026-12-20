# Prompts sprites « monde vivant » (n'importe quelle IA image)

Le jeu charge automatiquement les planches déposées dans `assets/vie/`. Fichier absent = on garde le dessin par code. Rien d'autre à modifier.

## Règles communes (à coller dans chaque prompt)
> Pixel art sprite sheet for a medieval isometric city-builder, warm golden-hour palette (olive greens, ochre, terracotta #C9622B, stone grey), thin dark-brown outline (no pure black), 3-tone shading, crisp hard pixels, no anti-aliasing, no blur, no text, no watermark, no ground shadow, no background scenery. Perfectly flat solid pure green #00FF00 background (nothing green in the character). Poses laid out in an even grid of equal cells, each pose centered in its cell with the same scale and the feet/bottom resting on the same baseline, generous empty margin around each pose, nothing touching cell borders.

Conseils : joindre en référence une capture du jeu (ex. `art/apercu_ecran_titre.jpg`) pour le style. Générer chaque planche en une fois ; si l'IA déforme la grille, regénérer (le code recadre chaque pose tout seul, donc la précision au pixel n'est pas nécessaire, mais **le nombre de colonnes/lignes doit être exact**). Format PNG, au moins 1024 px de large, fond vert vraiment uni.

## Fichiers attendus
| Fichier (dans `assets/vie/`) | Grille | Contenu |
|---|---|---|
| `villageois.png` (+ variantes optionnelles `villageois1.png`, `villageois2.png`, `villageois3.png`) | 4 colonnes × 2 lignes | ligne 1 : marche vue de face (vers le bas-droite), ligne 2 : marche vue de dos (vers le haut-droite) |
| `canard.png` | 4 × 1 | nage, profil tourné vers la droite |
| `lapin.png` | 4 × 1 | saut, profil tourné vers la droite |
| `renard.png` | 4 × 1 | marche, profil tourné vers la droite |
| `oiseau.png` | 4 × 1 | vol, battements d'ailes, profil tourné vers la droite |
| `papillon.png` | 4 × 1 | battement d'ailes, vu de dessus/trois-quarts |

Toutes les créatures regardent à droite : le jeu les retourne tout seul pour aller à gauche. Les porteurs (sac, bûche…) sont ajoutés par le code : dessiner des villageois **sans rien dans les mains**, bras le long du corps.

## 1. Villageois — `villageois.png` (4 colonnes × 2 lignes, 8 poses)
« [Règles communes] Sprite sheet of a medieval peasant villager, small chibi proportions (head about 1/3 of the height), simple tunic (muted red or blue), brown trousers, leather boots, short hair or a simple cap, arms hanging at the sides, empty hands. Grid of 4 columns × 2 rows, 8 poses total. Row 1: walk cycle seen from the front, three-quarter view walking toward the bottom-right of the screen, 4 frames (contact, passing, contact, passing). Row 2: the same character seen from behind, three-quarter view walking toward the top-right, 4 frames. Same character, same colors and same size in all 8 poses. »
Variantes : redemander avec « tunic green / ochre / purple, brown / blond / grey hair, a straw hat » → `villageois1.png`, `villageois2.png`, `villageois3.png`. Plus il y en a, plus la foule est variée.

## 2. Canard — `canard.png` (4 × 1)
« [Règles communes] Sprite sheet of a mallard duck swimming on water, side view facing right, cute and chunky, green head, white neck ring, brown chest, grey body, orange beak. 4 frames in one row: gentle paddling cycle (body bobbing slightly, head forward). No water drawn, only the duck, 4 identical-size poses. »

## 3. Lapin — `lapin.png` (4 × 1)
« [Règles communes] Sprite sheet of a wild rabbit hopping, side view facing right, brown-grey fur, white tail, long ears. 4 frames in one row: 1 sitting still, 2 crouching to push off, 3 mid-air stretched, 4 landing. Same size in every pose, bottom of the paws on the same baseline (the mid-air pose stays on the baseline, the game adds the height). »

## 4. Renard — `renard.png` (4 × 1)
« [Règles communes] Sprite sheet of a red fox walking, side view facing right, orange-red fur, white chest and white tail tip, dark legs, bushy tail. 4 frames in one row: trotting walk cycle (legs alternating), head slightly lowered. Same size in all poses, paws on the same baseline. »

## 5. Oiseau — `oiseau.png` (4 × 1)
« [Règles communes] Sprite sheet of a small bird in flight (swallow / sparrow), side view facing right, brown-grey back, light belly. 4 frames in one row: wing flap cycle (wings up, mid-up, down, mid-down). Same size in all poses, centered. »

## 6. Papillon — `papillon.png` (4 × 1)
« [Règles communes] Sprite sheet of a small butterfly, three-quarter view from above, bright orange wings with dark edges and white dots. 4 frames in one row: wings fully open, half closed, closed upright, half open. Same size and centered in each cell. »

## Intégration (déjà faite dans le code)
- Découpage : largeur ÷ colonnes, hauteur ÷ lignes ; fond vert #00FF00 rendu transparent ; chaque pose est recadrée et posée par le bas, centrée.
- Tailles en jeu : villageois ≈ 58 px de haut (monde), canard 20, lapin 26, renard 30, oiseau 22, papillon 16 (échelle déduite de la pose la plus haute de la planche).
- Pour tester : déposer un fichier dans `assets/vie/` et recharger la page (vider le cache si besoin).

## État (20/12)
Planches générées par Mycs, nettoyées (fond vert détouré, ombres/planches parasites retirées, poses choisies et réassemblées en 4 poses) : villageois ×5 (rouge, vert, jaune, violet, rose), canard, lapin, renard, oiseau, papillon dans `assets/vie/`. Script de nettoyage : `tools/vie_build.py` (+ `tools/vie_pack.py`), à relancer si on régénère une planche (sources dans `/tmp/up` à adapter).
