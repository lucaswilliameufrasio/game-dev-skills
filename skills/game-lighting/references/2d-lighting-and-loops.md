# 2D lighting and loop checks

Use this for layered 2D scenes where local lights, reflections or parallax
should clarify a landmark, route or interactive object. It also applies to
animated menus and environmental loops. The workflow works with any renderer.

## Stage the scene

1. Choose the landmark and the route the viewer should read first. Mark the
   foreground, play layer and distant layers. Anchor surfaces and their
   lighting to their own layer coordinates so camera movement keeps lights
   and reflections aligned with their sources.
2. Establish a readable base with the scene's key and fill. Add only the
   local lights with a job. For a reflected source, check where its image
   should meet the surface and which foreground objects should cover it.
   If the renderer has separate material and lighting inputs, use its
   diagnostic views to catch shadows or highlights applied twice.
3. Pick a scene and seed, viewport, camera, tick, and quality setting.
   Capture the final frame with a named light or group on, then toggle
   just that group and capture again. Keep exposure and grading fixed
   unless the test explicitly measures adaptive exposure. If linked
   reflections or effects turn off with the lights, list them as part of
   the same treatment.

## Check stills and motion

| Capture | What to verify |
| --- | --- |
| On/off pair | The intended landmark or route is easier to find. Nearby silhouettes and UI still read; bloom does not hide the light's source. Inspect at intended display size before examining crops. |
| Material, light, emissive or depth views, when available | Trace the change to its cause. Check geometry and material passes separately from lighting; use the final composite to judge readability. |
| Moving capture at target quality | Move the camera or the subject through the lit region. Watch for sliding shadows and reflections, abrupt exposure changes, shimmering edges and light filling space it should not reach. For pixel art, check at native size and integer scale where supported. |
| Loop and export | Compare the rendered frames at time zero and the intended loop period using the same seed and settled renderer state. Use exact pixels when the render is deterministic; otherwise set a tolerance for known variation. Inspect the last and first displayed frames together, with the last captured one frame before the period. Decode the actual export and verify duration, frame count and playback through the seam. An endpoint match alone does not establish smooth motion. |

Record the named light, the landmark, the viewport and internal render
resolution, the renderer/device, the captures and a timing sample from the
same route and tier if performance matters. For a browser effect with a
graphics requirement, also test the actual unsupported path; record whether
the user gets a poster, a video, or clear instructions. A result from an
isolated scene or a title loop establishes only that scene's behavior.
