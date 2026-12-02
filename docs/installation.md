# Install Game Development Skills

## Codex with GPT-6 Astra

Astra is a model hosted by Codex. Select it in your Codex interface if available, or start the CLI with `codex --model gpt-6-astra`. Skills use [Codex local discovery locations](https://developers.openai.com/codex/build-skills/#where-codex-loads-local-skills), including `.agents/skills/` in the game repository or `~/.agents/skills/` for personal use. See [OpenAI’s Astra guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra). No model-specific files, configuration, or MCP servers are required.

Copy the contents of `game-dev-skills/skills/` into the chosen skill directory, one folder per skill; keep full folders including references and assets. To use the director, copy all folders for its full routing catalog. For browser advice alone, copy `game-browser-development/` and any domain specialists you intend to invoke. Inspect the destination first; move or reconcile any same-name install rather than merging versions. Codex also supports symlinked skill folders; use actual copies if portability across Windows setups matters.

Example in a POSIX shell, using absolute paths after checking for same-name folders:

```sh
mkdir -p /path/to/game/.agents/skills
cp -R /path/to/game-dev-skills/skills/. /path/to/game/.agents/skills/
```

In PowerShell, after the same collision check:

```powershell
New-Item -ItemType Directory -Force 'C:\path\to\game\.agents\skills'
Copy-Item -Recurse 'C:\path\to\game-dev-skills\skills\*' 'C:\path\to\game\.agents\skills'
```

Start Codex in the game project. Use `/skills` to check discovery and `$game-director` or `$game-browser-development` to invoke explicitly. A fresh session can pick up changes if the host hasn't reloaded metadata. To check implicit routing, ask in a fresh session to audit a browser-first 3D target and propose a playable slice; look for `game-browser-development` in the selected skill evidence. Repeat with a desktop title that has an optional web export and expect no browser specialist. If the host truncates or limits discovery, use explicit invocation and inspect the Codex skill list before changing skill metadata.

## Other Agent Skills clients

Use the client’s documented project or user skill directory. If it recognizes `.agents/skills/`, the same local layout works; otherwise copy the full folders to its supported root. Explicit invocation and automatic discovery differ per host. Install changes apply only to the host/project you choose; game code never imports this collection.

To update, take a known revision and replace only collection-owned folders after checking local edits. To uninstall, remove only the folders you installed. MCP setup is separate and optional; discover operations before configuring anything.
