---
name: winter-picture-skill
description: "Transform one or more reference photographs into polished editorial picture compositions while keeping the photographic region faithful. Supports two peer templates: a matte-cream split postcard with a realistic photo above and ink-wash flat illustration below, and a 9:16 vintage torn-paper collage with real photography below, aged fiber paper above, and distressed screen-print marks. Use when users ask for Winter Picture Skill, Winter Photo Skill, 米白明信片, 水墨扁平解构, 竖向二分构图, 撕纸拼贴, 做旧纸张, 丝网版画, or a photo-based editorial art series."
license: "Personal learning and use only; commercial use prohibited. See README.md."
---

# Winter Picture Skill

Turn reference photographs into editorial compositions using one selected template per output. Keep the real-photo region faithful and derive all illustration, print marks, and colors from that photograph.

## Template selection

Treat both templates as peers:

1. **Matte-cream ink-wash postcard** — Read [references/template-ink-wash-postcard.md](references/template-ink-wash-postcard.md). Use when the user asks for 米白明信片、水墨扁平解构、竖向二分、画册明信片, or wants a recognizable illustrated echo of scenery, architecture, landmarks, boats, or travel photographs.
2. **Vintage torn-paper screen-print collage** — Read [references/template-torn-paper-screenprint.md](references/template-torn-paper-screenprint.md). Use when the user asks for 撕纸拼贴、做旧纤维纸、丝网版画、纪实拼贴、复古胶片, or wants strong material contrast and an archival editorial mood.

If the user explicitly names a template, use it. If they do not:

- Default to the matte-cream ink-wash postcard to preserve existing behavior.
- Prefer torn-paper screen-print only when the request clearly emphasizes collage, torn edges, aged paper, screen printing, or a 9:16 archival poster.
- When processing a mixed series and the user authorizes selection, choose per image; keep each selected template internally consistent.

## Workflow

1. Inspect every input image directly. Extract subject, layout, spatial rhythm, palette, light, textures, and any existing text or watermark.
2. Select exactly one template for each output and read its complete reference file before composing the prompt.
3. Treat the uploaded photograph as the sole content source. Do not introduce unrelated scenes, objects, colors, or symbols.
4. Decide the preservation level. When the user expects the photograph to remain unchanged, generate only the non-photographic art region and assemble it with the source using the deterministic compositor in `scripts/compose_picture.py`. Use a whole-image generative edit only when exact preservation is not required, and describe the photographic result as visually faithful rather than unchanged.
5. Compose the prompt in the selected template's required order. State the image role, describe source-specific adaptation, include exact text, then append constraints and the avoid list.
6. Generate with the available image-generation tool. For deterministic assembly, generate the paper/illustration region as a separate image, then run `python3 scripts/compose_picture.py --layout ink-wash --photo SOURCE --art ART --output RESULT.png` or use `--layout torn-paper`. The script requires Pillow and performs resizing/cropping/compositing only; it never regenerates the photo. If the source is an unsupported MPO disguised as JPG, convert it to a standard PNG first.
7. Validate against the chosen template's checklist. If a check fails, iterate with one targeted correction while repeating photo-preservation invariants.
8. For a series, use one final output per source image. Never merge unrelated reference photos unless the user explicitly requests compositing.

## Shared validation

- The photographic zone remains recognizably faithful to the source.
- Generated marks and colors are traceable to visible facts in the source.
- The two material zones are clearly distinct and intentionally composed.
- If the user supplies an English phrase, it appears exactly once. If they do not, derive one short phrase from the visible scene; omit text when a meaningful phrase cannot be inferred. Never add gibberish, watermarks, logos, labels, dates, or extra text.
- The result has generous negative space and no accidental frame, mockup, or unrelated decoration.

## Resources

- [references/template-ink-wash-postcard.md](references/template-ink-wash-postcard.md): original matte-cream ink-wash template.
- [references/template-torn-paper-screenprint.md](references/template-torn-paper-screenprint.md): vintage torn-paper screen-print template.
- [references/examples.md](references/examples.md): worked prompt adaptations for the original ink-wash template.
- `examples/`: visual references. Use them only to understand the template language; never copy their subjects into a new image.
- `scripts/compose_picture.py`: deterministic assembly for preserving the source photograph instead of asking a generative model to redraw it.
