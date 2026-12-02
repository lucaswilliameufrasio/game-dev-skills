---
name: game-combat-design
description: Implement game combat rules, virtual hit detection, ability timing, feedback, and encounter counterplay.
license: MIT
---

# Design game combat

For each ability define commitment, windup, active interval, recovery, interruption and cooldown. Start with a single readable exchange: attack, counter, consequence. Log a stable attack/target identity so multi-frame overlap produces one hit per declared interval. Pick ray, sweep or volume in line with the game's motion and camera; compare debug geometry to silhouettes at real speeds.

Choose event ordering for simultaneous effects and overlapping immunity explicitly. Avoid audiovisual confirmation before the decided outcome, especially in multiplayer. Verify miss, graze, intended multi-hit, cancellation and target death, then observe two human players under pressure.

Finish when rule tests match the visible exchange, counterplay is legible, and timing/feedback evidence exists for a representative encounter.
