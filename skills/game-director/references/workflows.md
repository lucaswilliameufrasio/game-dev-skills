# Example director routes

These are hypothetical workflows and sample report rows. They contain no executed gameplay results. Read the corresponding engine and genre packs through the registry.

## Stylized cooperative tower defense in Godot

Keep the project's Godot renderer and existing scene composition, one map and two distinct heroes. Route `game-art-direction`, `game-level-design`, `game-multiplayer`, `game-multiplayer-qa` and `game-visual-qa`; combine tower defense and cooperative hero defense. Use installed Godot editor/debugger and two local project instances; prefer runtime session controls when a compatible bridge exists. Play placement across one route change, a rush wave and one hero disconnect; capture both clients and route/authority state. Review the shared objective and tower silhouette through intense effects.

Sample row: **multiplayer · not tested** — expect shared wave and objective after reconnect; retain dual screenshots and the authority tick log after running scenario TD-02.

## Three.js browser multiplayer FPS

Preserve the installed Vite/Three.js versions and existing server contract. Browser-first 3D adds `game-browser-development`; select `game-input`, `game-multiplayer`, `game-multiplayer-qa` and `game-visual-qa` for spawn-to-match work; use the FPS pack. Launch the built web client and local server; use Playwright contexts, a headed browser for pointer lock, optional runtime state, and renderer counters. Test clean and impaired RTT, focus recovery, maintained fallback renderer, and real rejoin without duplicate seat.

Sample row: **input · not tested** — expected mouse capture recovery and no stuck movement; retain headed clip and input-state trace for FPS-01.

## Isometric RPG

Assume existing Unity project and single-player scope. Route `game-level-design`, `game-input`, `game-persistence`, `game-visual-qa`; use the isometric pack. Build one roof-obscured encounter with click-to-walk and continue via save. Use a standalone player and local screenshots; retain path/click debug logs. Target same scene at near/far zoom and a supported old save. Do not route multiplayer from the RPG label.

Sample row: **visual-consistency · not tested** — expect party and hazard visible across roof transitions; retain camera A/B clip for RPG-03.

## Arcade racing game

Assume existing Bevy desktop game and wheel support out of scope. Route `game-feel`, `game-input`, `game-balance`, `game-playtest` plus racing pack. Use local packaged game, controller, frame trace and seeded ghosts; no service needed. Play launch, bad corner, reset, finish and retry at two frame caps. Compare lap validity and sector times plus novice recovery feedback.

Sample row: **balance · not tested** — expect recoverable error without checkpoint skip; retain lap log and driver notes for RACE-02.

## Existing game: polish plus performance

Assume desktop Unreal game with an optional web showcase that is not the shipping game. Route `game-visual-polish`, `game-visual-qa`, `game-lighting` and `game-performance`; use Unreal pack and the existing art direction. Gather packaged-build captures and Unreal Insights traces at a fixed action beat before changing shadows/materials; repeat camera, settings, build mode and hardware. Check silhouette clarity alongside GPU frame-time tails.

Sample row: **performance · not tested** — expect p95 GPU frame time within the project's declared budget; preserve paired traces for POLISH-01.
