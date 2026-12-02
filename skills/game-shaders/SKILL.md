---
name: game-shaders
description: Author or diagnose engine-compatible game shaders and materials, including fallback and GPU verification.
license: MIT
---

# Build portable shader behavior

Confirm installed renderer, shading language, precision, color pipeline and material extension API. Define inputs and expected output on basic shapes; reuse a supported material path unless a specific visual requirement needs custom code. Bound variant combinations and guard unstable math at extremes.

Check correct sRGB/linear handling, normals and depth under representative lighting; test low precision, device/backend differences, compile warm-up and fallback. Compare GPU timings before shipping a costly effect.

Finish with runtime output on target backends, visible fallback behavior and profiling/variant evidence at the worst representative material view.
