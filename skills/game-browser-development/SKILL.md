---
name: game-browser-development
description: Build, test, and ship browser-first 3D games, or games explicitly targeting the Three.js, TypeScript, Vite, and Rust multiplayer stack. Covers browser lifecycle, rendering fallback, delivery, and runtime evidence.
license: MIT
---

# Browser-first game development

1. Identify the player’s browser/device tiers, current launch/build commands, installed versions, and authoritative state boundaries. Keep existing decisions and user requirements. For a new slice with no established stack, consider Three.js + TypeScript + Vite, Svelte/Tailwind for a substantial DOM shell, Rapier for collision/simulation, and native Rust with binary WebSockets/Protobuf when competitive or shared state needs a server. Adopt each only for an identified need. The game repository owns its code and toolchain.
2. Define one real journey from URL to interactive play, then exit/rejoin if applicable. Choose renderer fallback behavior, startup and frame budgets, gameplay criteria and the minimum browser/OS matrix before extending content. Test via HTTP(S); for a double-clickable distribution, verify `file:` explicitly or show visible serve instructions before attempting module loading.
3. Read only the references needed for the work:
   - [Client, tools and platform](references/client.md): Three.js, TS, Vite, Svelte/Tailwind, graphics tiers, browser input/audio, developer hosts.
   - [Authority and wire contract](references/multiplayer.md): Rapier, native Rust, binary WebSocket/Protobuf, browser-specific synchronization.
   - [Assets, budgets and delivery](references/delivery.md): loading, runtime performance and release topology.
   - [Runtime evidence](references/verification.md): Playwright, optional MCP, playable/visual release checks.
4. Implement the smallest playable slice through the actual browser entry point. Keep UI reactivity off the rendering tick; keep simulation cadence independent of presentation. Exercise slow startup, resize, focus/loss of capture, fallback rendering and repeat entry on the supported tier. For multiplayer, verify state from two live clients and the authoritative host.
5. Record build, browser/OS/GPU, graphics path, scenario, expected result and artifacts in the project’s existing docs; use the [browser evidence matrix](assets/browser-evidence.md) if needed. Keep `game-multiplayer`, `game-network-performance`, `game-art-direction`, `game-performance`, and QA/release specialists responsible for deeper domain work; select them only when the task requires it.

Finish with an inspected live gameplay capture, a repeatable journey and measured budgets for the relevant targets, or the specific untested/blocked rows. A working Vite build, mocked socket, or headless screenshot alone cannot demonstrate playability on shipping hardware.
