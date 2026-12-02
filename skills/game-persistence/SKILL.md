---
name: game-persistence
description: Design save games, progression persistence, versioned migrations and recovery including interrupted or retried writes.
license: MIT
---

# Preserve player state

Identify which facts persist and separate authored configuration from player data. Version formats explicitly; pick atomic replace or transactions and validate before committing. Keep a last known good recovery path if interruption is plausible. Store stable identifiers; do not persist transient object references.

Exercise current roundtrip, oldest supported saves, malformed/truncated input, full storage and retry after interruption. Archive a sanitized fixture for each supported migration. Never silently discard progress or replace an unreadable save with defaults.

Finish with migration and restore evidence, observable failure/recovery UX, and documented account/device ownership.
