# Procedural 2D impact effects

1. Define the outcomes a player must distinguish, such as a blocked strike, an ordinary hit, and an armor-breaking hit. Make the wind-up legible in the action itself, then anchor the contact shape at the target or contact point. Separate outcomes by silhouette and timing as well as color.
2. Fire from confirmed gameplay events. Give the contact beat a compact, high-contrast shape and optional shards or trail a short tail. For comfort mode, keep the contact marker but omit the flash, shake and spreading debris. Leave damage, knockback, input windows, and simulation randomness independent of presentation.
3. Cap active instances and per-instance draw work. Expire or recycle effects on the game clock and clear them on scene exit. Snap pixel-art shapes to their native pixel grid before scaling.
4. Capture before contact, at contact, and after dissipation on the same scene, camera and seed. Include a crowded encounter and comfort mode. Check that cues stay recognizable and don't cover actors or HUD, and record rendering cost under a representative burst.

[pixelfx](https://github.com/patch-gg/pixelfx) is a reference for studying timing and authored silhouettes. Adapt the pattern to the game's palette and rules. If importing code or artwork, record the exact source revision and applicable notices.
