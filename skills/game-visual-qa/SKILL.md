---
name: game-visual-qa
description: Inspect rendered game output and compare screenshot or motion regressions under controlled conditions.
license: MIT
---

# Inspect visual evidence

Capture fixed scene/seed, camera and timestamp per resolution, renderer and OS tier. Pair a still for layout/collision cues with motion for transitions, flicker and clipping. Include bright/dark, busy and small-viewport states. Inspect images at normal scale; crop details for diagnosis, not as sole proof.

Use per-tier baselines and mask only known nondeterministic pixels. A missing or blank canvas cannot pass a visual diff. Compare before/after under matched settings; route style fixes to `game-visual-polish`.

For interaction variants from `game-ui-ux`, capture before input, first visible change, first accepted input and return. Pair those frames with input and focus traces. For cutout impostors from `game-shaders`, replay view changes and LOD crossings in both directions and retain timecodes of pops, shimmer, clipping and shadow discontinuity.

Finish with annotated artifact links, repro coordinates/timing, and explicit status for every requested view.
