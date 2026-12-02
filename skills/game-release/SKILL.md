---
name: game-release
description: Verify a game release candidate, packaging, store/runtime configuration, licensing and rollback readiness.
license: MIT
---

# Prepare a release candidate

Identify build revision, platform/channel, artifacts, required gates and compatibility policy. Test clean install or launch through the shipping path, update with existing save/session, first playable loop and recovery. Check permissions, production endpoints, debug features disabled, licenses and attribution in the package, and usable error messages for stale content.

Record artifact integrity and versions. Verify rollback limits (saves, schemas, multiplayer overlap) in a controlled environment before approval. Store proof with the release record; never infer package fitness from a dev run.

Finish when required release gates for each declared target have verified evidence and release approval is separate from rehearsal.
