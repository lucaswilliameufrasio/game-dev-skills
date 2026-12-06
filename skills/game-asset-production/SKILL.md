---
name: game-asset-production
description: Author, optimize and import reusable game models, textures and materials using Blender or procedural pipelines.
license: MIT
---

# Produce game-ready assets

Lock engine units, axis, pivot and deformation constraints before modeling. Block silhouette at final viewing distance, then detail on surfaces that survive the camera. Use shared materials, consistent texel density, correct color/data map settings and purposeful UV seams. Generate procedural variants only where they can share texture/material cost.

Keep editable sources separate from optimized exports. Round-trip one mesh through the real importer; inspect normal orientation, transforms, skinning, collider and mip levels. Fix unapplied or mirrored scale and broken tangents at the producer path, since per-import fixes drift.

When setting up or debugging Blender export, follow the [source-to-runtime pipeline](references/blender-pipeline.md).

For a 2D game that uses 3D only during authoring, follow [orthographic sprite baking](references/orthographic-sprite-baking.md). For third-party procedural assets, use the parametric-library reference in `game-asset-acquisition` to qualify and bake variants.

For a composite pixel sprite sourced from an approved clip, use [video-to-sprite production](references/video-to-sprite-production.md) to recover the native grid, keep the pivot stable and test the exported atlas in the game.

Finish with repeatable export settings, inventory entry, a runtime capture, and measured geometry/material/texture costs under budget or recorded exceptions.
