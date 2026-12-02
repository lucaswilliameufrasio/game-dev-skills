---
name: game-multiplayer-qa
description: Test real game clients under concurrent joins, latency, jitter, disconnects, reconnects and authoritative synchronization.
license: MIT
---

# Test convergence and recovery

Use a local or approved test server, separate sessions and a repeatable match seed. Establish clean two-client behavior first. Add declared latency/jitter/loss and capture the actual observed conditions. Drive simultaneous input, late join, disconnect during a shared action and reconnect near grace expiry.

Compare server identity, tick and outcome to each visible client; transient prediction may differ, durable outcomes must converge. Verify stale sessions, duplicate rewards and slow-client recovery with before/after evidence. Repeat at planned concurrency; don't treat mocks as a network pass.

Finish with a scenario matrix, impairment parameters, dual captures and server telemetry for all judgments.
