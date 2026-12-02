---
name: game-network-performance
description: Measure game traffic and tune replication, relevance, staleness and slow-client behavior under controlled conditions.
license: MIT
---

# Optimize measured network cost

Record per-player bytes, message rates and sizes, tick lag, queue age, snapshot staleness and correction frequency at target occupancy. If idle state dominates, encode only relevant changes; if peaks hit when players cluster, cap scheduling work and prioritize gameplay-critical relevance. Choose snapshot rates separately from simulation tick rates.

Verify relevance entry/exit, baseline reset and slow receivers with reproducible impairment. Beware compression that trades lower bytes for tick overruns or stale snapshots.

Finish with before/after distributions at identical load, documented per-player and room caps, and correctness while budgets are stressed.
