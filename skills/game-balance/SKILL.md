---
name: game-balance
description: Evaluate game difficulty and strategy viability with repeatable scenarios, sensitivity sweeps, and human play evidence.
license: MIT
---

# Evaluate balance

State the intended player cohort, skill floor, viable choices and acceptable outcome range. Use seed sets and controlled repetitions to compare strategies; retain bad seeds rather than dropping them. Sweep one important parameter around baseline, collecting outcome distributions, time-to-complete and resource margin. Look for dominant strategies or cliffs hidden by an average win rate.

Automated agents bound numerical behavior; play with novice and experienced humans to catch discoverability and execution burden. Change mechanics or feedback if numeric tuning fails to solve the observed issue.

When testing sustained engagement or a longer session, use [Pacing and player experience](references/pacing-and-player-experience.md). Compare actual pressure and decision gaps across the run. Treat a bot's survival and a human's enjoyment as different outcomes.

Finish with comparison data, changed parameters, reproducible seeds and documented scope limits for the balance claim.
