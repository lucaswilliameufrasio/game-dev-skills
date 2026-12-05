---
name: game-performance
description: Diagnose game CPU, GPU, memory, loading and frame-pacing regressions from comparable representative measurements.
license: MIT
---

# Measure before optimizing

Set budgets per target tier and gameplay scenario. Pick a short repeatable route through representative play, including the busiest expected view and the first appearance of expensive assets or effects. Fix the seed, camera, input sequence, graphics settings and sample duration; record the build, device, backend, actual render resolution and refresh rate for each run.

Separate cold start through first control, steady play after warm-up, and a sustained run on thermally constrained targets. Record p95/p99 frame duration and visible stalls; mean FPS can hide both. Use physical target hardware for performance claims and keep emulation, editor and software-renderer results separate. For portable devices, compare runs at a similar starting temperature and power mode.

Compare a reduced render resolution to probe GPU scaling, then corroborate with a profiler. Examine busy frames, GC, shader compilation and repeated load/unload. Track actual load stalls, transfer bytes and memory separately; label estimated GPU residency and unavailable counters explicitly.

Change one bottleneck at a time. Repeat the same scenario on the same device tier and verify visuals and controls alongside the trace. Keep an optimization when it moves the targeted metric without breaking another budget or degrading the required experience. Finish with paired captures/traces, reproduction details, remaining budget misses and untested tiers.

For foliage and other alpha-heavy scenery, hold the distant LOD, instance seed, atlas and material fixed while comparing proxy geometry. Record GPU pass time, submitted geometry, atlas bytes and end-to-end frame pacing separately. Measure switching policy on the same route in a second experiment, using the cutout impostor procedure in `game-shaders`.
