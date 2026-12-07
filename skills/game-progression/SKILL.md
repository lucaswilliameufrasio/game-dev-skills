---
name: game-progression
description: Design experience, unlocks, equipment and rewards with recoverable progression across sessions.
license: MIT
---

# Design progression

Distinguish new player choices from power growth. Map when representative players earn and use each unlock, including short or losing sessions. Prefer a change in play options if power inflation invalidates earlier encounters. Check prerequisites for circular dependencies and ensure players can make progress after a failed attempt.

For a meaningful choice, write what the player will do differently with each option and when each is useful. Put that trade-off on the offer and give visible or audible feedback when the effect actually helps. Track offer → selection → first effective use → independent reuse under a different constraint. Count stat ranks separately from new tactics. If choices keep arriving but players repeat the same action, examine the options and feedback before lowering the XP threshold.

Exercise just below, exactly at and above each representative threshold; verify the effect and the notification. Test reload during a grant and confirm each reward is issued once. Test old saves when thresholds move; route schema changes to `game-persistence`.

Finish with a time-to-unlock curve, actual earn/equip/use evidence, and recorded treatment of older or interrupted progression.
