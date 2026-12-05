---
name: game-feel
description: Tune perceived responsiveness, movement, camera and animation feedback, including comfort settings.
license: MIT
---

# Tune game feel

Record a normal movement/interaction at target frame rates. Compare input receipt, simulation action and first visible response; separate delayed rules from slow camera or animation. Buffer narrowly timed intentional inputs when missed presses are the problem; adjust acceleration or braking when the action responds immediately but feels hard to control.

Tune one feedback layer at a time and compare matched clips. Test abrupt reversal, interrupted actions and low frame rates. Avoid stacking shake, FOV changes and hit-stop into lost control; keep critical timing understandable with motion effects reduced.

For narrow jump windows or contact effects, use [Jump windows and contact feedback](references/jump-windows-and-contact.md) to isolate eligibility, queued intent, simulation pauses and presentation.

For jumps or tricks with important landings, test whether predicting contact with the gameplay collider improves flow. Start by using the prediction to time animation or pose. If steering assistance is part of the design, bound the correction, let current input override it, and keep collision and failure rules authoritative. Compare assisted and unassisted attempts at valid landings, near misses and late direction changes, including touch input where supported. Check that a failed jump still looks and feels attributable to the player's action.

Finish with a repeatable input scenario, before/after timing or clips, and tester feedback at shipping settings including the comfort alternative.
