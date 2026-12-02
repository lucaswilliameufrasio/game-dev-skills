---
name: game-visual-qa
description: Inspect rendered game output and compare screenshot or motion regressions under controlled conditions.
license: MIT
---

# Inspect visual evidence

Capture fixed scene/seed, camera and timestamp per resolution, renderer and OS tier. Pair a still for layout/collision cues with motion for transitions, flicker and clipping. Include bright/dark, busy and small-viewport states. Inspect images at normal scale; crop details for diagnosis, not as sole proof.

Use per-tier baselines and mask only known nondeterministic pixels. A missing or blank canvas cannot pass a visual diff. Compare before/after under matched settings; route style fixes to `game-visual-polish`.

Finish with annotated artifact links, repro coordinates/timing, and explicit status for every requested view.
