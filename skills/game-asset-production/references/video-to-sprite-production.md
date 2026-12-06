# Convert an approved clip into a game-ready pixel sprite

Start with one character view, one repeating movement and one action that
returns to its neutral pose. Review source, reference and output rights with
`game-asset-acquisition`. Use this workflow for a flattened sprite; use
`game-pixel-art-generation` when outfit or equipment layers must remain
interchangeable, and [orthographic baking](orthographic-sprite-baking.md) when
the editable source is a 3D scene.

## Lock the source and extract

1. Lock the native grid, palette, ground anchor, direction, frame dimensions
   and transparency. Leave room for the largest silhouette or prop reach.
   Record the original frame timing. If making a video input from pixel art,
   enlarge by an integer factor with nearest-neighbor sampling. Prefer a
   lossless RGB or alpha-capable intermediate when you control encoding.
2. Decode the clip and align it to the approved pose. With a stable camera,
   establish the lattice once and reuse it across frames. Check the 1× view
   before and after applying the palette or removing a flat background.
   Palette membership alone cannot show that each cell kept its intended
   color. Inspect thin features, intended holes and isolated pixels: cleanup
   can alter useful alpha even after a lossless extraction.
3. Retain the untrimmed frame plus its anchor in the source record. If you
   crop the atlas, subtract the crop origin from the anchor and verify that
   the frame reconstructs at its original world position. Use a fixed scale
   and nearest sampling at import. Detect blank or border-touching frames
   before atlas trimming; inspect edge contact rather than treating all
   border pixels as clipped.

## Verify the runtime handoff

- Put a short lossless round-trip control through the same export and
  importer. Compare RGBA at the shared pivot, counting alpha and color
  changes separately. For a clip without ground truth, inspect key poses and
  silhouettes in motion. Deliberately shift one pivot or force a frame
  against the boundary and verify the corresponding check rejects it.
- Keep playback duration and loop policy explicit. Look at the first/last
  seam, contact at gameplay speed, interruption and return to the neutral
  pose in the real camera. A seam metric is a diagnostic; inspect motion
  before approving. Use `game-animation` for timing and event ownership:
  replaying, skipping or interrupting sprite frames must not replay a
  gameplay effect that belongs to the simulation.
- Check atlas size, additional texture requests and actual draws. If adding
  frames to an existing compressed atlas inflates or alters it, compare a
  small separate texture with the combined atlas under the same budget.
  Confirm the game renders the new cells, even when the rest of the journey
  would pass using old sprites. A per-frame source tag makes the choice
  explicit: if one added frame lacks it, the renderer silently samples the
  old atlas at the new coordinates and the journey still looks plausible.
- Before choosing a generator, compare it with manual authoring under the same
  brief and acceptance bar. Measure time to the accepted import, including
  rejected takes, selection, cleanup, export and runtime review. A test on
  clips made from existing frames validates processing and import only.
  For the manual baseline, transform the whole frame and keep it anchored on
  the foot line; moving body and legs as independent parts opens holes at the
  joints at this scale. Squash, stretch and a small shear around the anchor
  produce a readable weight shift, and a separate lifted limb can add the
  action's intention.
