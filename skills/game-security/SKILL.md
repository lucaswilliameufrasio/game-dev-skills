---
name: game-security
description: Review defensive game trust boundaries, authoritative validation, abuse limits, and safe production configuration.
license: MIT
---

# Defend game invariants

Map credentials, sessions, matchmaking, economy and competitive results across trust boundaries. Enforce ownership and range/rate limits before expensive server processing; treat client claims as intent. Design abuse limits per session and resource, and use privacy-preserving, bounded logs. Do not rely on hidden client fields or manual moderation as the only guard.

Review local defensive tests for invalid ownership, replay rejection, and malformed-message handling; use generated fixtures and test accounts. Check production defaults for secrets, debug endpoints, scoped privileges and dependency status.

Finish with documented invariants, test evidence of rejection without unauthorized state changes, and prioritized findings by player impact.
