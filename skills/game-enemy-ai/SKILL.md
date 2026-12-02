---
name: game-enemy-ai
description: Design and debug readable enemy behavior, navigation, difficulty, and scalable decision scheduling.
license: MIT
---

# Build readable enemy AI

Start with a state machine when transitions are few; use a behavior tree when reusable priorities and interruptions justify it. Separate perception, decision, navigation and execution. Store why each transition occurred in bounded debug telemetry. Define what enemies can sense and give players observable reaction cues.

Test occlusion, changing paths, unreachable targets, lost targets and multiple agents at a choke point. Bound and stagger path decisions; avoid immediate replanning each tick and infinite pursuit. Tune mistakes and reaction timing before adding artificial health.

Finish with observed counterplay, representative state/path traces, an unreachable-target recovery check and a measured agent-count budget.
