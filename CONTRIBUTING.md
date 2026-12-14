# Contributing

This is a living document. Corrections, sharper wording, and missing
capabilities are all welcome.

## What belongs here

- **Capabilities, not products.** The reference is deliberately vendor-neutral. A change
  that names a specific tool belongs in an implementation guide, not in this architecture.
- **One concern per box.** If a proposed box is really two responsibilities, argue for the
  split. If a new box only restates a neighbour, argue for the removal instead.
- **Plain language.** The audience includes people who do not work in data engineering.
  If a sentence only lands for someone who already knows the answer, rewrite it.

## Proposing a change

1. Open an issue describing what should change and why. If it affects the diagrams, say
   which stage or plane.
2. For anything larger than a wording fix, wait for agreement before writing the code. A
   capability added to one diagram usually has to appear in the guide, the inventory, and
   at least one worked flow.
3. Submit a pull request. Keep the technology-agnostic, educational tone.

## Regenerating the diagrams and pages

The following are generated, not hand-written:

| Generated | From |
| --- | --- |
| `diagrams/dataArchitectureReference.svg` and its PNG | `tools/poster_builder.py` |
| `diagrams/mlAiOverview.svg`, `diagrams/llmRetrieval.svg` and their PNGs | `tools/diagram_builder.py` |
| `examples/img/*.svg` and their PNGs | `tools/diagram_builder.py` |
| `examples/*.md` | `tools/page_builder.py` |
| the "Worked Flows That Use This Stage" block in each guide chapter | `tools/page_builder.py` |

```bash
python3 -m tools.build --check   # fail if anything on disk is stale
python3 -m tools.build --write   # regenerate SVGs, PNGs and pages
```

`--check` is the useful one in review: it fails when a diagram or page no longer matches
its source. Rendering needs [resvg](https://github.com/linebender/resvg); `pngquant` is
used when available to keep the PNGs small.

Only the guide chapters, the README and this file are hand-authored. The inventory comes from the spec in
`tools/poster_builder.py` — cards, sections, band membership, geometry and colours
live there — and `diagrams/wordmark.png` is the logo every SVG embeds. Editing the
SVG by hand makes `--check` fail; change the spec and run `--write` instead.

## Colour

One hue per phase, the same values the yoruma maps use for this architecture: gray for
sources, blue for integration, green for storage, lime for serving, orange for
consumption; indigo for the governance & metadata band and charcoal for platform &
control. Header bars use the darker shade, panel washes the pale one, and card text stays
ink on white. Teal `#08829C` is the brand accent and means one thing only: this card is
on the flow's path in `examples/img/`. Do not colour a card to mean a stage.

The five stage hues are a diagram convention, not brand colours — the ValdezData palette
stays server, blueprint and fiber. Change them in `tools/poster_builder.py` (inventory)
and in the `head`/`wash` arguments of `tools/diagram_builder.py` (tool views).

## Before opening a pull request

- `python3 -m tools.build --check` passes.
- Every new capability appears in the inventory, and in the guide chapter that owns it.
- If you add a worked flow, add it to `ORDER` in `tools/page_builder.py` so the index,
  the matrix, and the guide cross-links pick it up.