---
name: game-playtest
description: Play a real build, reproduce game issues and collect gameplay evidence and human feedback.
license: MIT
---

# Play representative journeys

Write each scenario with build, seed/start point, device, player goal, normal inputs, expected state changes and stop condition. Run first-entry, core loop, failure, retry and cleanup as relevant. Use gameplay APIs only to control setup; do not seed the result under test. Capture logs and screenshots/clip at named checkpoints.

Record exact repro steps, frequency and severity for failures. Observe humans without coaching for subjective questions; distinguish discomfort, misunderstanding and preference. Bots help cover repeatability, not fun.

For human comparisons, capture the condition and timed checkpoints, let participants stop freely, and retain both exits and reasons for continuing. Record assistance and missing observations so a later-stage score does not silently exclude early losses or people who stopped. Use `game-balance` to shape a comparison of pacing or difficulty.

For repeatable end-to-end simulation, use [deterministic playtest bots](references/deterministic-bots.md).

Finish with reproducible scenarios, build-linked artifacts, and a scoped decision or remaining test gap.
