---
name: game-pixel-art-generation
description: Generate modular 2D pixel-art characters and sprite atlases with swappable body, hair, clothing or equipment layers, directional anchors and shared animation data. Use for deterministic 2D sprite composition, outfit variants and layer-order QA.
license: MIT
---

# Generate modular 2D pixel art

Start from an authorized 2D reference and one approved character. Lock the native grid, silhouette, palette slots, light direction, transparent color policy and world-to-pixel scale. Choose a common untrimmed frame and ground pivot. This pipeline composes authored 2D parts; use `game-asset-production` for sprites baked from 3D.

1. Separate appearance (body, hair, outfit, front/back equipment layers) from movement. Key a pose by action, direction and frame. Store its duration, integer anchor positions and back-to-front layer order; keep events and collider ownership with the game timeline. Give each part a local attachment point, and place it at `pose anchor − part attachment` in the shared frame. Splitting a sleeve or hand into layers may be necessary when a prop passes in front of the torso but behind the hand.
2. Author one body, two outfits and a single-sided accessory. Compose the same walk and a second action in eight directions. Mirror only after checking handedness, asymmetrical marks, lighting and the action's intent; mirror placement and occlusion consistently or author separate views. Add 16 directions only when intermediate steps demonstrably read better at display size.
3. Validate required pose/part combinations up front. Make composition deterministic by fixing inputs, palette mapping, anchor rounding and layer order; fail for a missing required part or attachment. For a baked atlas export frame rect, pivot (and untrimmed size/offset if trimmed), duration and stable pose ID. For runtime composition, batch where the renderer permits and rebuild only on changes. Choose using the [comparison and import checks](references/composition-checks.md).
4. Verify native-size import and integer-scaled playback. Turn through all directions, swap mid-walk and mid-action, and check rear/near-hand depth swaps, ground pivot, palette, collider and event order. A cosmetic swap keeps playback phase and cannot repeat, cancel or alter gameplay events.

Finish with editable layers, motion/appearance contracts, repeatable export or composition, and evidence from the target runtime. Generation assistance is optional; the workflow can use a pixel editor and local scripts.
