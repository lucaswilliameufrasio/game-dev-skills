# Compare live interaction variants

## Build a controlled map task

Pick one player goal, such as locating a route marker, pinning it and returning to
movement. Keep the same scene, camera, map data, binding, initial focus, device,
and pause/input policy. Reset state between variants. Make the alternatives
meaningfully different: instant overlay, sliding side panel that retains world
context, and full-screen replacement. Reuse actions and content across all three.

Put the primary task up front. Use action labels that predict the destination
(e.g. “Open route map”); reveal secondary filters via an explicit labelled control.
If a live map layer is unavailable, keep a usable base map or route list and
explain the capability loss without trapping the player. When movement is reduced,
skip the slide or cut directly to the destination with the same usable controls.

## Drive the normal controls

| Checkpoint | Record and check |
| --- | --- |
| Before | Same scene/start state, opener focused, movement accepted. |
| Opening | Timestamp action receipt and first visible acknowledgement; capture the transition, including interruption on a rapid cancel. |
| First valid input | Press the next intended action immediately; log when it works and what has focus. Check the world does not also consume that input. |
| Return | Cancel or complete the task using supported inputs. Confirm the original focus or appropriate gameplay target is restored, movement works, and no delayed action reopens the map. |

Exercise each variant with keyboard/controller/touch as supported, including a
small viewport, changed bindings, reduced motion, unavailable capability and
repeat open/close. Inspect a clip or ordered frames beside an input/focus trace;
mark first presented acknowledgement, first usable input and completed action
separately. A DOM update or render callback alone does not establish presentation.
For a server-owned action, show local acknowledgement as pending, correlate it
with a request ID, then reconcile on confirm, reject or timeout. Test correction
without duplicating rewards or falsely marking success.

Rotate variant order across players to reduce learning effects; keep the task
and setup constant. Record task success, errors, measured delays and recovery
separately from preference. Ask which element caused the preference, what it
changed in the task, and what to avoid. For example, if retained terrain helps
players maintain direction but the slide delays recognition, try an immediate
side panel next. With automation alone, report behavior and measured checkpoints;
leave the preference and perception conclusion open.
