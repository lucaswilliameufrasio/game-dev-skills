---
name: game-platform-portability
description: Maintain desktop, browser and mobile compatibility with platform services, graphics/input tiers and real packaging tests.
license: MIT
---

# Validate on target platforms

Define supported OS/architecture, graphics, storage, input and lifecycle capabilities and separate developer hosts from shipping targets. Isolate platform seams only where variants exist. Use asset paths and commands that respect case sensitivity and spaces; test focus/suspend, orientation, and resource permissions through platform-native launch.

Exercise package install, normal loop, shutdown/resume and update on a representative real target; emulation covers layout/logic but not physical device performance. Verify reduced graphics and unsupported features present an actionable path.

Finish with a target matrix recording versions, native versus emulated checks and explicit gaps.
