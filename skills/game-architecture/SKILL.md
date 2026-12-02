---
name: game-architecture
description: Design or evolve game system boundaries, authoritative state, lifecycles, and engine-specific integration while preserving current project conventions.
license: MIT
---

# Shape game architecture

Trace a real command and identify who owns state, clocks, serialization and asset lifetime. Keep rendering/UI as consumers of state; route rules-changing actions through explicit commands. Use the project's native scene, object or ECS lifecycle before introducing another abstraction. Split a system only where independent testing, substitution or ownership solves an observed problem.

Review create, reset, checkpoint, and teardown together; global state that survives a reload often produces duplicate handlers or stale entities. Introduce changes along one playable path and maintain save/protocol compatibility where applicable. Document interfaces with the installed engine's supported APIs.

Finish when normal startup, reset and shutdown exercise the new boundary without duplicate writes or listeners, and a regression check proves the intended ownership.
