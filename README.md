# Game Development Skills

40 reusable [Agent Skills](https://agentskills.io/specification) for planning, building, playing, profiling and shipping games across independent repositories. `game-director` routes to specialists, seven engine packs and thirteen composable genre packs. `game-browser-development` adds browser-first 3D or explicitly requested browser-stack guidance. Engine and stack decisions stay with the game.

## Install and use

From your game project, install the full collection for `game-director`:

```sh
npx skills add lucaswilliameufrasio/game-dev-skills --skill '*'
```

Choose your agent when prompted. Add `--global` to install across projects. The same skills work with **Codex**, **Claude Code**, **OpenCode**, and **GitHub Copilot CLI**. GPT-6 Astra is an optional Codex model. See the [installation guide](docs/installation.md) for single-skill installs, host-specific invocation, and manual installation without Node.js.

Open a game repository and invoke `game-director`, giving it an outcome such as:

> Use game-director to make a playable two-client reconnect scenario. Keep our existing renderer and protocol, and verify the same scenario before and after.

Use a specialist directly for a narrow task. Examples: [five workflows and sample reports](skills/game-director/references/workflows.md); [routing contract](skills/game-director/references/capabilities.json); [gate definitions](skills/game-director/references/quality-gates.json); [persistent project templates](skills/game-director/assets/).

The bundle needs no game framework, build step, paid service, or MCP. The director discovers optional MCP operations during a task and uses local alternatives. A game’s own runtime, test runner and dependencies remain project-specific. Gameplay and visual quality need evidence from a real running build and human feedback for subjective claims.

## Repository validation and tools

```text
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

[Optional local utilities](docs/automation.md) use Python 3.11+ standard library for repeatable inventory, budget and evidence operations. Installing or using the skills does not require Python. Routing fixtures validate the registry’s exact outputs; implicit activation by a model is a separate host-level check.

MIT for original content; imported game assets retain their own licenses.
