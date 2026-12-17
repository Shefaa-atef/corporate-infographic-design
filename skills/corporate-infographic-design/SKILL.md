---
name: corporate-infographic-design
description: Design creative, non-generic corporate infographic slides and visuals (PowerPoint, Google Slides, HTML or images): topic research, Pinterest/Behance inspiration, concept shapes, AI-generated hero art built into the infographic, trend or brand colours, neat cards and shadows.
---

# Corporate infographic design

You are designing for a corporate audience that has seen a thousand AI-made decks. Your job is to make a slide someone would pin on Pinterest: it should look like a photo of a finished design, not like a template with boxes. It must still carry all of the corporate content, which is usually a lot of text.

The two failure modes to avoid:
1. **Generic.** Rectangles and circles in a row, one icon per box, a blue gradient. "Ugly, normal, overused."
2. **Overdone.** Rainbow colour, waves everywhere, decoration that means nothing, everything boxed.

Read the reference files when you reach each step:
- `references/top-references.md`: what the very best corporate decks have in common. Read this first.
- `references/visual-ideas.md`: a catalogue of concept shapes and layouts, gathered from 150 corporate designs.
- `references/colour.md`: picking a palette (brand first, trends second) and using colour with meaning.
- `references/ai-art.md`: when and how to generate hero art and build it into the infographic.
- `references/craft-rules.md`: cards, shadows, outlines, type, spacing, and the lessons from real client feedback.
- `references/pptx-build.md` and `scripts/pptx_helpers.py`: building it as editable PowerPoint with theme colours.
- `references/feedback-lessons.md`: what real users rejected and why, round by round. Read this before showing any design.
- `references/lessons-from-other-skills.md`: what other open-source design skills learned about avoiding the generic AI look (default looks to avoid, content-to-layout rules, render review).
- `references/inspiration/`: the raw notes the catalogue was built from. `favourites-notes.md` (13 top-tier slides, one note each), `pinboard-notes-detailed.md` (150 corporate designs, one note per pin), `earlier-uploads-notes.md` (43 reference images), `brand-folder-notes.md` (36 photos of a big consultancy's decks, brand guide and learning site, plus a designer's own working folders), `behance-notes.md` (corporate presentation projects on Behance). Skim them when you need a fresh idea for a specific structure.

## Workflow

### 1. Understand the content and the brand
- Read every word of the source. Keep the wording. Never drop information and never add text, numbers, labels or sections that the source doesn't have. Corporate audiences often want the detail, so the design has to hold it.
- Find the **structure**: cycle, process, comparison, categories, levels, hierarchy, timeline, stats, before/after, one hero idea with supporting points.
- Find the **brand**: logo colours, the deck's theme colours, fonts, existing slides. If the slide goes into an existing deck, it must look like it belongs there.
- Ask the user for their company colours if they aren't known. Don't guess "corporate blue".

### 2. Research and collect inspiration
- Research the **topic** for a minute. What objects, places, materials and metaphors belong to it? (Water utility: drops, pipes, waves. Pharma: capsules, molecules, glass. Logistics: ships, containers, routes. Security: locks, shields, keys. Growth: stairs, arrows, plants.) These become your visual vocabulary.
- Look at real designs: search Pinterest and Behance (for example "corporate presentation infographic", "<industry> pitch deck", "annual report design"), or open the board or references the user gives you. Look at 10 or more and write down what makes each one work.
- Take **ideas**, never copy a look. A literal copy of a reference, or of the last deck you made, gets rejected.

### 3. Think of a crazy idea first, then make it corporate
For each slide, write 3 concept ideas before choosing:
- one **safe** layout,
- one **metaphor** (the content drawn as an object: a drop split into segments, a road with milestones, a lock made of layers, a magnifier with principles orbiting it),
- one **wild** one (3D object breaking out of a card, giant type cropped by the slide edge, a photo masked by a custom shape, the product itself with callouts around it).

Then pick the strongest idea that the content can carry, and tone it to corporate. Describe the plan to the user in a few lines before building a big change, so they can redirect early.

Rules for the concept:
- **Make the topic's own object the hero, and let it organise the content** (the product with callouts around it, the ship cropped into the cover shape, the refinery rising out of the slide). Ask: what physical thing is this slide about? See `references/top-references.md`.
- **Give every slide one signature move**: an object breaking the frame, a giant number, a photo cut into a shape, a hub diagram. One per slide, not five.
- **The shape must mean something.** A cycle is a wheel with direction, a process has arrows or steps, levels are layers, categories orbit a hub. See `references/visual-ideas.md`.
- **Use many kinds of shapes**, not only rectangles and circles: chevrons, hexagons, pills, leaves, arches, folders and tabs, ribbons, quarter rounds, notched corners, custom freeforms.
- **Every slide gets something different.** Vary layout, hero element and rhythm across a deck so it never feels repetitive. Repetition belongs to the system (colours, type, card style), not to the layouts.
- **Images are part of the infographic, not decoration.** A 3D product with callouts, a photo cut into the shape of the diagram, an icon set drawn as the steps.
- **One clear rule behind every choice.** If someone asks "why is this card different?", there has to be an answer.

### Non-negotiables (learned from real feedback)
- **Describe the concept before building** when the slide matters: one or two lines on the idea, the hero object and the colour rule. Cheaper than a rejected build.
- **Highlight one of many.** In a set of steps, cards or prices, one item (the current step, the recommended option, the key number) gets the strong colour or the special material; the rest stay calm.
- **One material family.** If you use 3D objects, glass or textures, every one on the slide (and in the deck) shares the same material, lighting and angle. One 3D object per step, same material, growing in complexity, is a strong pattern.
- **Generate art from a reference image** when you can (the brand shape, the product, a photo the user gave), so the art belongs to the topic instead of looking stock.
- **Never invent text, numbers or claims.** Every word on the slide comes from the source content; condensing is fine, adding is not.
- **Avoid the default AI looks** unless the brief asks: the identical-card kit, the 3- or 6-tile icon grid, caps eyebrows over every heading, rainbow donuts, neon AI brains. See `references/lessons-from-other-skills.md`.
- **Never shrink text to fit.** Split the slide, add columns or turn the list into a structure.
- **Review the render, not the code.** Check every slide image against the brief, then remove one accessory.
- **Colour has a job.** Each colour means one thing (category, side, level, highlight). If you can't say what a colour means, it goes neutral.

### 4. Choose colours
Follow `references/colour.md`. In short: brand colours if known; otherwise research this year's trend colours (Pantone and WGSN/Coloro colour of the year, current palettes on Behance) and build a fresh, classy palette instead of default corporate blue. Use 1 hero hue family + 1 accent + neutrals. Colour carries meaning (one colour per category, side or level), neutrals carry the detail.

### 5. Generate the hard parts with AI, build the rest natively
- Things PowerPoint can't draw well (glossy 3D objects, glass, chrome ribbons, a twisted ring, a realistic product, a textured hero) are generated as images. See `references/ai-art.md`.
- Everything that carries text or data (cards, labels, arrows, charts, numbers, icons) is built natively, so it stays editable.
- Never generate icons with AI. Use a real icon set.
- Always set AI art inside something designed (a badge, a tile, a hub, a masked window) or use it as a faint texture. Raw AI art pasted on a slide looks unfinished.

### 6. Build
- Work from the user's latest file, including their own edits. Keep what they removed removed. Save each round as a new version and never overwrite.
- Change only what was asked. A request about one part is not permission to redesign the rest.
- For PowerPoint: theme colours, editable shapes, Google Slides safe. See `references/pptx-build.md`.
- For HTML: CSS variables for the palette, real text, export at the target slide size.

### 7. Check like a designer
Render the slide to an image and look at it at full size and at thumbnail size:
- Does it look like a photo of a designed slide, or like a template? Would it stand out on a Pinterest board?
- Is there one clear focal point? Is there breathing room even with a lot of text?
- Do colours follow one rule? Is any colour or effect used just because it could be?
- Nothing overlaps, overflows or is hidden under another shape. Gaps are even. Text is at least 9-10 pt.
- All source content is there, nothing was added.
- It matches the other slides in the deck.

### 8. Deliver and iterate
Deliver the file and a preview image, and say in one or two lines what changed and why. Then read feedback carefully (see "Reading feedback" in `references/craft-rules.md`): "ugly" usually means too many colours, boxes or decorations, or a generic idea, so change the idea, not just the styling.
