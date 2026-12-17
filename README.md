# Corporate infographic design skill

A skill for Claude (and other agents that read SKILL.md skills) that designs creative, non-generic corporate infographic slides: PowerPoint, Google Slides, HTML or images.

It exists because AI-made decks all look the same: rectangles in a row, an icon per box, a blue gradient. This skill makes the agent work like a designer instead:

1. read all the content and find its structure,
2. research the topic and look at real designs on Pinterest and Behance,
3. come up with a safe, a metaphor and a wild concept before choosing,
4. pick colours from the brand, or from current trends (colours of the year) when free,
5. generate the hard parts (3D objects, glass, ribbons, hero art) with an image model and build the rest as editable shapes,
6. render, check and iterate with the user.

## Contents

```
skills/corporate-infographic-design/
  SKILL.md                 the workflow
  references/
    top-references.md      what the very best corporate decks have in common
    visual-ideas.md        content structure -> visual idea catalogue, shape vocabulary, image and layout ideas
    colour.md              palette choice (brand first, trends second) and colour-with-meaning rules
    ai-art.md              when and how to generate art, and how to build it into the infographic
    craft-rules.md         cards, shadows, type, spacing, and lessons from real client feedback
    pptx-build.md          python-pptx build notes, gotchas, Google Slides safety
    feedback-lessons.md    what real users rejected and why, round by round
    lessons-from-other-skills.md  what other open-source design skills learned (with links)
    inspiration/
      favourites-notes.md          one note per slide on 13 top-tier corporate slides
      pinboard-notes-detailed.md   one note per pin on a 150-design inspiration board (duplicates marked)
      pinboard-notes.md            the short one-line-per-pin version
      earlier-uploads-notes.md     one note per reference image (43 images)
      brand-folder-notes.md        one note per photo of a consultancy's house style and a designer's working folders (36)
      behance-notes.md             notes on corporate presentation projects from Behance
  scripts/
    pptx_helpers.py        theme-colour helpers: fills, gradients, muted outlines, soft shadows, cards, text, icons
    recolor_art.py         recolour AI art into palette colours while keeping its shading
```

## Install

- **Claude (claude.ai / desktop)**: add the `skills/corporate-infographic-design` folder as a skill (zip it and upload it under Settings > Capabilities > Skills).
- **Claude Code**: copy the folder to `~/.claude/skills/` or to your project's `.claude/skills/`.

## Requirements for the PowerPoint path

`pip install python-pptx lxml pillow numpy cairosvg`, LibreOffice for previews, and an open icon set such as `npm install @phosphor-icons/core`.

## Contributing

Ideas, new visual patterns and before/after examples are welcome. Keep additions general (no client names or brand assets).
