---
name: game-multiplayer
description: Design or implement authoritative game state, replication, interpolation, prediction, reconciliation and reconnect.
license: MIT
---

# Establish match authority

Map ownership separately for player intent, authoritative outcome, local predicted pose and remote presentation. Use explicit tick and command identities. Start with authoritative round trips; add anticipation or prediction only for actions with measured latency problems and replayable logic. If hit validation rewinds state, bound history and measure fairness across RTT tiers.

Use an explicit join/ready/active/ending state machine and rejoin from a fresh snapshot with stable identity. Verify duplicate actions, corrections and disconnect after reward/round transition. Test outcomes using two real clients plus server facts, not client UI alone.

Finish with documented authority and correction/grace policies and repeated convergence evidence under approved induced network conditions.
