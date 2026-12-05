# Cutout impostors for distant scenery

Use tighter proxy geometry when transparent parts of an alpha-tested quad
dominate fragment work. Extra triangles, vertex work, divergence and shadow
passes can erase the gain. Keep the quad as the control and test an irregular
tree and a porous static prop (e.g. a ruined arch). A proxy around the outer
silhouette still shades interior holes unless geometry explicitly excludes them.

## Bake and build

1. Bake a shared pivot, bounds and UV convention across sampled azimuths and
   elevations. Export alpha with color, and normal/depth when required for
   relighting, intersection or parallax. Pad and dilate atlas tiles, preserve
   alpha coverage through mips, and reconstruct depth/normals in a consistent
   space. Record camera ranges, alpha cutoff, filter and atlas revision.
2. Compare a quad, a radial fan with an enclosing outline, and horizontal
   trapezoid strips with independent left/right bounds per band. For a fan,
   use an enclosing hull with a valid interior center (or verify the outline
   is star-shaped around the center); outer ray samples alone can cut off
   features between rays. For strips, bound the entire band, including its
   narrowest and widest scanlines; welding or reducing endpoints must preserve
   those bounds. Compare a conservative triangle only at tiny projected sizes;
   it can cover more screen area than a quad and may need UVs outside the tile.
   Prevent sampling neighboring tiles there.
3. Render each candidate against the quad with the same sampled alpha,
   filtering and UV mapping. Compare surviving pixels, including at mip
   changes, view interpolation, quantized vertices and screen subpixel offsets.
   Use conservative bounds for all contributing views, padding for the filter
   footprint and quantization error, and inspect intermediate parallax views
   if the shader reprojects depth. Missing occupied pixels fail coverage;
   smaller submitted area alone is not proof. Associate proxy validity with
   the bake and shader settings; a rebake requires revalidation.
4. Use a valid quad for stale or invalid contours in covered views, and the
   source mesh when view coverage or lighting/shadow/depth behavior falls
   outside the impostor contract. Exercise both fallbacks. Example negative
   case: add a side branch to one bake, reuse the old outline, and verify the
   coverage check fails before switching to the quad.

## Camera and motion checks

Choose transitions by projected size and camera angle rather than a single
world distance. Add hysteresis and validate both directions. Replay eye-level
traversal, overhead views, zoom and grazing angles, including an orbit between
baked views and a slow crossing of each LOD threshold. Check clipping,
silhouette loss on navigation landmarks, pops, shimmer, ghosting and shadow
continuity. Record motion and timecodes under intended AA, lighting and shadow
settings. Inspect stills at those timecodes for diagnosis. Count both LODs
during crossfades in the cost comparison.

## Paired GPU experiment

- First lock the distant LOD and vary only proxy geometry. Use the same assets,
  atlas and fragment material, alpha cutoff, draw strategy, instance seed/count,
  route, view angles, output resolution, shadow policy and AA. Include a dense
  view and a negative control with few objects and little empty area.
- Establish that the target is GPU-limited with a profiler and a resolution
  probe, then reset to the fixed comparison settings. Warm shaders and atlas,
  repeat matched runs in alternating order, and annotate device, renderer,
  driver, build and settings. Take GPU-pass timings and end-to-end p95 frame
  duration as different metrics. Discard timer samples invalidated by a
  disjoint event. CPU submission, software rendering, raster area and
  fragment-count estimates cannot stand in for measured target GPU time.
- Record submitted vertices/indices and instances, draws, and atlas memory
  (actual residency if available; otherwise label format/mip-derived bytes as
  estimates). Pair the trace with coverage checks and moving captures. Change
  projected-size bands or crossfade policy in a second experiment holding
  geometry fixed. Keep a variant only if gains repeat within a shipping tier
  and motion, memory and fallback remain within budget.
