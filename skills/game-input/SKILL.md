---
name: game-input
description: Implement device-independent game actions, remapping, focus transitions and accessible controls.
license: MIT
---

# Implement action-based input

Define an action map with contextual priority, press/release semantics, analog ranges and bindings. Choose deadzones and sensitivities from hardware samples, and consume one-shot actions only once across ticks. Clear held state when focus changes or devices disconnect; avoid menu/game bindings firing together.

Check conflicts and reset/default behavior, device hot swap, save/load, text entry, simultaneous inputs, and hold/toggle alternatives. Ensure prompts reflect actual bindings and touch controls respect safe areas and system gestures.

Finish with real device coverage per supported mode and reproduction for movement, cancellation, remap persistence, and focus regain.
