# AI-generated art

AI images are how a slide gets the "this looks like a real designed piece" quality that native shapes can't reach. Used badly, they are the most obvious sign of an AI deck. These rules keep them on the right side.

## When to generate

Generate the elements PowerPoint can't draw well:
- glossy or glass 3D objects (a capsule, a lock, a shield, a cube, a sphere, a globe),
- chrome, glass or fabric ribbons, twisted rings and flowing abstract shapes,
- a metaphor object for the topic (a moss-covered cube for sustainability, a glass medical cross, a clay alarm clock, a rocket),
- a visual pun on a title,
- a texture (a ring's arc, a ribbon, waves of light) to use faintly in a corner or on a header,
- realistic product or industry imagery when no real photo exists.

Don't generate:
- **icons** (use a real icon set such as Phosphor, Lucide or Material Symbols, in one style),
- anything with text, numbers or charts (build these natively so they stay editable and correct),
- logos or brand marks of real companies,
- photo backgrounds behind cards.

## How to generate

- Use whatever image model is available (ChatGPT/GPT image, Gemini, Firefly, Midjourney, or the user's own tool through the browser).
- **Always work from a reference image** when the user has one (their brand shape, an earlier art piece, a style they like). Text-only prompts drift into the generic AI look.
- Ask for: the object, the material (glass, chrome, matte clay, moss, frosted acrylic), the palette (name the exact hues), soft studio lighting, a **plain or transparent background**, centred with margin, no text.
- For a set (one per section), generate one piece first, get it approved, then make the variants from it so they match: same object, same lighting, different colour or detail.
- Recolouring is often better than regenerating: map the image's luminance onto each palette colour (see `scripts/recolor_art.py`).

## How to integrate (the important part)

Raw AI art dropped onto a slide looks pasted. Always do one of these:
- **Hub**: the art is the centre of the diagram (a ring holding the section letter and name, a globe with location pins around it, a magnifier with principles orbiting).
- **Badge**: the art sits in a round or rounded-square holder with a white halo, a thin muted outline and a small shadow, often overlapping the edge of a card.
- **Window**: the art is cropped into a shaped window (arch, circle, leaf, rounded card) as part of the layout.
- **Product with callouts**: the object in the middle with dotted lines or a curve to its labelled benefits.
- **Texture**: a cropped piece, faded from one side, baked at 10-45% opacity into the PNG, clipped to the shape it sits in (a header bar, a corner).
- **Bleed**: a large piece of a brand shape coming in from a slide edge or corner. Only a piece, never the whole object, and the same piece in the same place on every slide.

Then:
- Bake transparency and fades into the PNG itself. Don't rely on picture transparency settings (Google Slides ignores them).
- Remove the background cleanly (no grey fringe). Crop to the visible object.
- Match the art's accent colour to the slide palette, or let the art set the slide's accent (as on dark decks with one art piece per slide).
- Keep art at a consistent scale and position across slides of the same type.

## Restraint

- One hero art piece per slide at most. Supporting visuals are icons, photos or native shapes.
- If an AI element doesn't make the meaning clearer or the slide more memorable, leave it out.
