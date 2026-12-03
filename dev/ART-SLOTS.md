# Art slots — how the game's world is drawn

Every prop in the game's drawn world is asked for by name through one small layer
(`ART` in `dev/src/nabta-garden.html`). A slot has a fixed box and a fixed anchor, so
delivered art drops in without moving anything on screen.

## How it works

- `ART.get(name)` returns the art for a slot. If `art/manifest.json` lists that name,
  the delivered file `art/<name>.webp` is used. Otherwise a drawn fallback is painted
  at runtime. Same size, same anchor, same code path.
- `ART.url(name)` returns a data URL of the same art, for the HTML parts of the HUD.
- `ART.preload()` runs once when the adventure starts: it fetches `art/manifest.json`
  and loads the files it lists. If the manifest is missing, everything uses fallbacks.
  A missing manifest is not an error.

## The box

- Canvas: 200 x 200.
- Ground line: y = 196 (the bottom of the prop sits on it).
- Horizontal centre: x = 100.
- Anchor in the game: bottom-centre (`.setOrigin(.5, 1)`).
- Transparent background. No baked shadow on the ground line except a soft one.

Delivered art must be square, drawn on the same ground line and centred the same way.
Export at 400 x 400 or 512 x 512 for sharpness; the slot scales it down.

## Slots in use

| slot | what it is | used by |
| --- | --- | --- |
| `tree_round` | broad leafy tree | meadow, candy tree line |
| `tree_pine` | conifer | snow tree line |
| `tree_palm` | palm | sea tree line |
| `bush` | low shrub with berries | every tree line |
| `rock` | ground boulder | path obstacles |
| `drop` | water drop | thirsty plant hint |
| `star` | collectible star | floating pickups |
| `coin` | coin with a leaf mark | chest burst, HUD counter |
| `bfly` | butterfly | drifting decoration |
| `lock` | padlock | cage, progress bar |
| `sparkle` | four-point sparkle | chest |
| `alert` | red alert dot | bug warning |
| `dust` | puff | jump |
| `bloom` | open flower | goal progress (collected) |
| `seed` | empty ring | goal progress (remaining) |
| `tuft` | grass clump | fallback decoration |
| `flowers` | three daisies | fallback decoration |
| `cloud` | soft cloud | sky |

## Dropping in new art

1. Export each prop as a square PNG or WebP on the box above.
2. Save as `art/<slot>.webp` in the repo root.
3. Add the slot names to `art/manifest.json`, e.g. `["tree_round","bush","rock"]`.
4. Rebuild: `python3 dev/make.py`. Nothing else changes.

A slot left out of the manifest keeps its drawn fallback, so art can land one prop at a
time. If a file is listed but fails to load, that slot falls back to its drawing.

## Adding a slot

Add a painter to `P` in the `ART` block (same box, same anchor), then use
`ART.get('your_name')` or `ART.url('your_name')` where the prop is placed.
