---
name: game-project-audit
description: Identify a game's real engine, version, entry points, shipping targets, architecture, assets, and verification gaps before editing.
license: MIT
---

# Audit the current project

1. Locate repository instructions and executable targets. Resolve manifest declarations against lockfiles, then against installed executables or dependencies. For mixed repositories, tie each signal to its consuming target. Report declared, installed and verified API versions separately.
2. Trace boot → scene/match → a player action → state ownership → presentation. Identify simulation cadence, authority, persistence, data-driven content and teardown at the first transfer boundary. Identify first-party versus vendor paths and generated versus source assets.
3. Check game stage from executable features and project notes: prototype, playable slice, content production or release candidate. Confirm primary target from release docs/default entry point. Record secondary exports separately and flag contradictory evidence.
4. Record assets, tools, existing commands and representative scene. Run the project's smallest normal smoke workflow before edits if feasible. If startup fails, save the first useful log and isolate setup versus game failure.

Use [audit notes](references/signals.md) for tricky cases. Finish with an evidence-linked project profile, runnable command or concrete blocker, and a ranked list of gaps tied to the request.
