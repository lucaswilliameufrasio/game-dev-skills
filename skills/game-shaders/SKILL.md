---
name: game-shaders
description: Author or diagnose engine-compatible game shaders and materials, including fallback and GPU verification.
license: MIT
---

# Build portable shader behavior

Confirm installed renderer, shading language, precision, color pipeline and material extension API. Define inputs and expected output on basic shapes; reuse a supported material path unless a specific visual requirement needs custom code. Bound variant combinations and guard unstable math at extremes.

Check correct sRGB/linear handling, normals and depth under representative lighting; test low precision, device/backend differences, compile warm-up and fallback. Compare GPU timings before shipping a costly effect.

When material variety increases draw or texture cost, compare shared shader and material paths with per-material parameters. Measure whether draws actually drop; sharing shader source alone does not batch draws. Compare procedural or triplanar patterns against textured ones in the densest view, including fragment cost and aliasing at distance. For stylized outlines, compare near/far silhouettes in motion and fade distant ink if fine detail shimmers or obscures gameplay cues.

Use [Cutout impostors](references/cutout-impostors.md) to compare geometry around alpha-tested silhouettes, validate multiview coverage and define when to fall back.

Finish with runtime output on target backends, visible fallback behavior and profiling/variant evidence at the worst representative material view.
