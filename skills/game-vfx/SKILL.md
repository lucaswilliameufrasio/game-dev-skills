---
name: game-vfx
description: Design readable game effects for impacts, abilities and environments while controlling clutter, motion and fill cost.
license: MIT
---

# Design readable effects

Give each effect a gameplay purpose, readable anticipation/action/sustain, spatial anchor and maximum lifetime. Prototype timing with minimal shapes before adding layers. Reserve the strongest luminance and motion for the most important cues; support reduced-intensity settings without losing timing information.

Test several overlapping effects at typical and worst camera distances. Avoid trails that cover targets, unreadable particles on bright backgrounds, and excessive transparent overdraw. Verify pools cap emissions and expire resources after a repeat burst.

For code-driven 2D effects, use the [procedural impact recipe](references/procedural-2d-impacts.md).

Finish with a live sequence showing timing/readability and measured worst-case effect cost, including comfort mode.
