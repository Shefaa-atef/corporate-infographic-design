# Building in PowerPoint (python-pptx)

The goal is a slide the user can keep editing: real text, real shapes, theme colours.

## Setup

- `pip install python-pptx lxml pillow cairosvg numpy`
- Icons: `npm install @phosphor-icons/core` (or another open icon set), rendered to PNG with cairosvg in the colour you need. See `scripts/pptx_helpers.py: icon()`.
- Preview: `soffice --headless --convert-to pdf deck.pptx` then `pdftoppm -r 110 -png deck.pdf slide`.

## Theme colours

- Write colours as `a:schemeClr` (accent1-6, dk1/dk2, lt1/lt2, tx1, bg1) with `lumMod`/`lumOff` for tints and shades, `satMod` to desaturate, `alpha` for transparency. Never hard-code hex in shapes.
- Before mapping, set the palette into `ppt/theme/theme1.xml` (`a:clrScheme`) so accent1..6 are the colours you chose, and check it's there.
- Images can't follow the theme. Tell the user which elements are pictures.

`scripts/pptx_helpers.py` has `clr`, `fill`, `grad`, `gradn`, `line`, `shadow`, `shape`, `card`, `textbox`, `run`, `bullet` and `icon`.

## Gotchas

- In `spPr`, `a:effectLst` must come after `a:ln`, and the fill must come right after the geometry.
- In `rPr`, `a:solidFill` must come before `a:latin`.
- Chevron and pentagon depth = `min(w, h) * adj`. For a narrow, tall chevron, `adj = depth / width`.
- Rounded rectangle radius: `adjustments[0] = radius / min(w, h)`.
- Equilateral arrow tips look the same when rotated; use elongated triangles to show direction.
- Build curved or tapering shapes as one `custGeom` freeform with enough points (300+), not as slices.

## Google Slides safety (many users open decks there)

- No text outlines (they render black), no gradient text.
- No picture transparency (`alphaModFix`): bake opacity into the PNG.
- Vertical text: use a rotated textbox, not `vert270`.
- Keep custom fonts to ones Google Slides has, or accept the fallback.

## Delivering

- Save as a new version (`… v3.pptx`), never overwrite.
- Render a PNG preview and look at it before sending.
- Tell the user: what changed, which parts are pictures, and anything that won't recolour with the theme.
