# Install Game Development Skills

The collection uses the [Agent Skills standard](https://agentskills.io/specification). Use the same skill folders with any supported host. Discovery and invocation are host features; which model you select is independent.

## Install with `npx skills` (recommended)

The [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill) requires Node.js 22.20 or later. Run from your game project:

```sh
# Full collection, including the specialists used by game-director
npx skills add lucaswilliameufrasio/game-dev-skills --skill '*'

# Only the browser specialist
npx skills add lucaswilliameufrasio/game-dev-skills --skill game-browser-development

# List available skills without installing
npx skills add lucaswilliameufrasio/game-dev-skills --list
```

The installer lets you choose the agents. Add `--global` for a personal install across projects or `--agent <name>` to target a [specific agent](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). The Node.js requirement applies to this installer only; your game does not need it to use the skills.

## Choose your host

| Host | Project folder | Personal folder | Invoke in a session |
|---|---|---|---|
| [Codex](https://developers.openai.com/codex/build-skills/#where-codex-loads-local-skills) | `.agents/skills/` | `~/.agents/skills/` | `$game-director` |
| [Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load) | `.claude/skills/` | `~/.claude/skills/` | `/game-director` |
| [OpenCode](https://opencode.ai/docs/skills) | `.opencode/skills/` or `.agents/skills/` | `~/.config/opencode/skills/` or `~/.agents/skills/` | `@game-director` |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `.github/skills/`, `.agents/skills/`, or `.claude/skills/` | `~/.copilot/skills/` or `~/.agents/skills/` | `Use the /game-director skill to …` |

Use `.agents/skills/` for a shared Codex, OpenCode, and Copilot CLI install. Use `.claude/skills/` for Claude Code, OpenCode, and Copilot CLI. Use the client’s documented skill directory for any other Agent Skills host.

## Manual installation (without Node.js)

Copy the contents of `game-dev-skills/skills/` into the chosen skill directory, one folder per skill; keep full folders including references and assets. To use the director, copy all folders for its full routing catalog. For browser advice alone, copy `game-browser-development/` and any domain specialists you intend to invoke. Inspect the destination first; move or reconcile any same-name install rather than merging versions. Codex also supports symlinked skill folders; use actual copies if portability across Windows setups matters.

If you don't have the collection yet, run `git clone https://github.com/lucaswilliameufrasio/game-dev-skills.git`. In the examples below, `.agents/skills` is the destination for Codex, OpenCode, or Copilot CLI; replace it with your host’s folder from the table as needed.

Example in a POSIX shell, after checking for same-name folders:

```sh
mkdir -p /path/to/game/.agents/skills
cp -R /path/to/game-dev-skills/skills/. /path/to/game/.agents/skills/
```

In PowerShell, after the same collision check:

```powershell
New-Item -ItemType Directory -Force 'C:\path\to\game\.agents\skills'
Copy-Item -Recurse 'C:\path\to\game-dev-skills\skills\*' 'C:\path\to\game\.agents\skills'
```

## Verify discovery

Start your host in the game project. Use `/skills` in Codex or Claude Code, `@game-director` in OpenCode, or `/skills get game-director` in Copilot CLI. If a running session doesn’t see new files, use `/reload-skills` in Claude Code, `/reload` in OpenCode, or `/skills reload` in Copilot CLI; for Codex, open a fresh session.

For a routing smoke test, invoke the director and ask it to audit a browser-first 3D target and propose a playable slice. Expect it to select `game-browser-development`. Repeat with a desktop title that has only an optional web export and expect no browser specialist. Implicit activation varies by host and model.

### Codex with GPT-6 Astra

To use Astra specifically, select it in your Codex interface or launch `codex --model gpt-6-astra` if your account offers it. See [OpenAI’s Astra guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra). The skill install is the same as for other Codex models.

## Update or uninstall

If you installed via `npx skills`, run `npx skills update --source lucaswilliameufrasio/game-dev-skills` to update this collection, or `npx skills remove lucaswilliameufrasio/game-dev-skills` to remove it. Add `--global` if you installed globally.

For manual installs, replace or remove only the folders you installed, after checking for local edits. MCP setup is separate and optional; discover operations before configuring anything.
