---
name: game-performance
description: Diagnose game CPU, GPU, memory, loading and frame-pacing regressions from comparable representative measurements.
license: MIT
---

# Measure before optimizing

Select a build and target tier, a fixed scene/seed/camera, warmed versus cold run, and sample duration. Collect stalls and tails as well as averages. Compare a reduced render resolution to isolate GPU scaling, then corroborate with a profiler. Examine busiest frames, GC, shader compilation and repeated load/unload before changing assets or loops.

Change one bottleneck at a time; rerun the same scenario and verify visuals and controls. Avoid comparing editor/debug or software rendering with shipping GPU builds. Distinguish measured memory from estimated residency.

Finish with before/after captures and trace artifacts, remaining budget misses, and a repeatable worst-case workload.
