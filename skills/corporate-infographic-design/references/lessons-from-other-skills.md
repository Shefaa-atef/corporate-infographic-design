# Lessons from other design skills

Read December 2026. These open-source skills tackle the same problem (AI design that looks generic). Ideas are summarised in our own words; follow the links for the originals and their licences.

| Skill | What it is | What we take |
|---|---|---|
| [anthropics/skills: frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Distinctive web UI | The list of default "AI looks", plan-then-review, spend boldness in one place |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | Anti-slop web UI with a linter | Hard floor of never-dos; take stock of real material before designing; vary direction between builds |
| [jakob-meyer/unaverage](https://github.com/jakob-meyer/unaverage) | Studio-level design incl. decks and infographics | One tangible idea from the subject's world; every element justified in one word; visual "tells" checklist; save every round, ship the best |
| [sunchaokun/PPT-Design-Skill](https://github.com/sunchaokun/PPT-Design-Skill) | Editable PPTX design | Variance / density dials; content-to-layout rules; review the rendered PNGs against an acceptance list |
| [SlideSpeak/slide-design-skill](https://github.com/SlideSpeak/slide-design-skill) | Style-guided HTML slides | Claim headlines; a signature mark only on covers and dividers; "the system never does" list |
| [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | Design agent (prototypes, decks) | Concept score as a veto; real brand assets (logo, product, UI) matter more than colour values |
| [likaku/Mck-ppt-design-skill](https://github.com/likaku/Mck-ppt-design-skill) | Consulting-style PPTX | Keep a written log of layout pitfalls and fixes; compute positions from content, never hard-code |

## 1. Know the default looks, then avoid them unless the brief asks
AI design currently drifts to a few looks regardless of subject:
- cream background + serif display + terracotta accent;
- near-black + one acid-green or vermilion accent;
- newspaper hairlines and dense columns;
- the "card kit": identical rounded cards, same radius and same soft grey shadow on everything, gradient washes;
- template chrome: tracked ALL-CAPS eyebrow over every heading, "A · B · C" meta strings, mono labels, arrows glued to links, one word in italic or colour in every headline;
- category clichés: AI = neon brain or glowing blob, finance = blue-violet 3D card, sustainability = a leaf;
- data clichés: rainbow donut with a legend box, 3D pie, "10x / 99.9% / 10M+" stat banner;
- the feature-tile grid: 3 or 6 equal cards, icon in a tinted square, title, two lines.
Any of these is fine when the brand or brief asks for it. Never reach for one by default. For our corporate decks this matters most for the card kit and the tile grid: vary card size by importance, and let the hero object organise the content instead.

## 2. Plan, then attack the plan
Write the plan (palette with roles, type, layout sketch, the one idea) and ask: "would I have produced this for any similar brief?" If yes, change that part and say why. Concept is the first test: cover the text and logo; if the slide could belong to another client unchanged, it is a template.

## 3. One idea from the subject's world, used as a through-line
The strongest decks take one tangible thing from the client's world (their product, a document they use daily, their site, their map) and carry it through every slide. Abstract decoration (blobs, lines, dots) only if it comes from the brand.

## 4. Every element has a one-word job
Colour, size, outline, shadow, icon: each must be justifiable in one word (category, sequence, highlight, origin, state). No job, no element. Numbered markers only for real sequences.

## 5. Real material beats described material
Before designing, list what is real (numbers, names, quotes, photos, logo, product images, screenshots) and what is absent. Never invent figures, quotes, logos or testimonials. Ask for the logo, product images and screenshots before colour codes: they carry recognition.

## 6. Content-to-layout rules for text-heavy corporate slides
- Up to 5 short points: one column. 6-9: two columns, cards or a diagram. 10+: a real structure (matrix, map, timeline), never a long list.
- Never shrink text to fit: split the slide or edit.
- The first or most important item may lead; the rest stay visually subordinate.
- Headlines state the point ("Costs fall 18% in year one"), not the topic ("Cost analysis"), unless the client's template insists on topic titles.
- Set three dials per deck: variance (how much layouts change), density (how much text), motion. Keep them consistent with the audience.

## 7. Review the render, not the code
Render every slide to PNG and check it against a short acceptance list written from the brief: must-haves visible, nothing overflowing, one focal point, colour logic consistent, real content only, matches the rest of the deck. Squint test for hierarchy. "Remove one accessory" before delivering.

## 8. Keep a log and keep every round
Save each round. Ship the best one, not the last one. Record pitfalls and fixes (overlaps, overflow, Google Slides quirks) so they are not repeated; vary directions between projects so consecutive decks don't converge.
