---
name: game-animation
description: Build and verify rigging, retargeting, transitions, IK, and root-motion ownership in actual play.
license: MIT
---

# Integrate game animation

Choose gameplay-driven motion or root-motion ownership per action and define interruption, event markers and transition conditions. Retarget one clip, comparing bind pose, axes and bone mapping before batch authoring. Use blend spaces for continuous parameters and explicit states for committed actions. Add IK where the target matters to readability or contact, and clamp unstable or unreachable targets.

Check start/stop, slope traversal, repeated interruption, networking corrections and low FPS. Look for doubled displacement from controller and root motion, foot sliding and events fired twice on blends.

Use [locomotion contact QA](references/locomotion-qa.md) to quantify penetration and foot drift before final skinning and after reimport.

Finish with recorded transitions and contact cases in motion and verified gameplay event timing.
