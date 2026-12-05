---
name: game-lighting
description: Tune game lighting, shadows, exposure and atmosphere for play readability and platform budgets.
license: MIT
---

# Light the gameplay

Define the lighting hierarchy, exposure range and navigation cues in the target camera. Use baked lighting where content/static geometry makes it appropriate and dynamic lights where action changes need them. Compare a moving character crossing light zones and near/far shadow edges at the lowest quality setting.

Avoid fixing illegible exposure with blanket bloom or extra lights. Check probe transitions, bake seams, temporal shadow instability and dark silhouettes. Record per-scene shadow/light budgets and profile worst overlap.

If hard dynamic shadows are important and conventional shadows miss the budget, compare shorter shadow range, fewer casters, and a baked/dynamic split first. Consider virtual shadow maps only if the renderer and required hardware support them and measurements justify the added cost. Compare moving-camera seams or popping, GPU time and memory, and check that the lower tier preserves contact and navigation cues.

For layered 2D scenes with local lights, parallax, reflections or a repeating animation, use the [2D lighting and loop checks](references/2d-lighting-and-loops.md). Isolate the light that is meant to guide the eye and show which landmark or route becomes easier to read.

Finish with matched live captures at each required tier and proof that important characters/objectives stay legible through exposure transitions.
