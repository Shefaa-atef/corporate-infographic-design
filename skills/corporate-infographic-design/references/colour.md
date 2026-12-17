# Colour

## 1. Where the palette comes from

1. **The user's brand.** Ask for the company colours, logo or brand guide, or read them from the deck's theme. If the slide goes into an existing deck, use that deck's theme colours. This always wins.
2. **Free choice.** Don't default to corporate blue just because most companies are blue. Research what is current and choose something fresh and classy:
   - Look up this year's and next year's colour of the year. Pantone (for 2027: Aqua Splash, PANTONE 14-4812, a bright aqua; 2026 was Cloud Dancer, a soft white) and WGSN/Coloro (for 2027: Luminous Blue). Look up the exact values on the official pages; these change every year.
   - Look at what top Behance and Pinterest corporate decks use right now (for example: deep green + lime, charcoal + neon lime, electric blue + lavender, cream + navy, ice blue + glass, dark teal + mint, white + orange).
   - Match the industry's feeling: trust (blues, teals, navy), growth and sustainability (greens), energy and innovation (electric blue, lime, orange), premium (charcoal, deep green, cream, gold), health (aqua, mint, clean white).
   - Propose 2-3 palettes to the user with a one-line reason each, and recommend one.
3. **Inspiration the user sends** shows the *feel* they like (contrast, saturation, mood). It is not a palette to copy, unless they say so.

## 2. Palette structure

- **1 hero hue family** (3-5 tints and shades of one hue, or neighbouring hues like blue → turquoise → green).
- **1 accent** for highlights only (key numbers, the "current" step, a call-out).
- **Neutrals**: a dark (navy, charcoal or near-black) for titles and icons, a grey for body text, a light grey or tint for panels, white.
- Check contrast: body text at least 4.5:1 against its background.

## 3. Colour must carry meaning

- One rule per slide or deck: colour = category, or colour = side (entry blue / exit green), or colour = level (light to deep), or colour = status. Write the rule down before building.
- If several items are "equal", give them the same treatment. Don't make one card a different colour without a reason.
- Neutrals carry the details: body text, bullets, small icons, outlines, table lines. Brand colour goes on the hero shapes, headers, numbers and the main diagram.
- "Don't abuse colour" means not *everything* should be coloured. It does not mean "use only one colour".
- "More of colour X" means add X, not remove the others.
- Don't sprinkle a colour in a few places at the end ("looks added later"). If a colour is in the palette, give it a job.

## 4. Gradients

- Stay inside one hue family or move along neighbouring palette hues. Never rainbow.
- Use gradients on hero shapes (the main arc, the header bar, a big gradient card) and keep the rest flat. Many gradient tiles together tire the eye.
- Solid saturated gradients with white text look premium. Pale washes over big areas look cheap.

## 5. Things that go wrong

- Bright, saturated tinted outlines ("hurts the eyes"). Outlines are thin and muted: desaturate (for example satMod 45%, lumMod 50, lumOff 45 in PowerPoint) and add transparency.
- Large pale tinted backgrounds behind everything. Prefer white with tinted elements, or a deliberate dark or coloured section slide.
- Neighbouring categories in colours that are too similar to tell apart. Spread them across the palette.
- Colours that only exist in an image and can't follow the theme: say so when delivering.

## 6. In PowerPoint

Use theme colours (schemeClr accent1-6, dk1/dk2, lt1/lt2), with lumMod/lumOff for tints and shades, never hard-coded hex. Then the user can recolour the whole deck with Design > Variants > Colors. Set the theme's colour scheme to the chosen palette first. See `pptx-build.md`.
