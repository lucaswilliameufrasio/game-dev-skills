# Unreal Engine

Check `.uproject` engine association, installed Build.version, plugins, maps and target rules. Engine forks can share version labels: verify the actual engine commit and matching docs/source. Respect Actor/Component lifecycles, Blueprint/C++ boundaries and gameplay authority. PIE may hide cook/load errors and listen-server bias; test standalone and packaged server/client where applicable. Use Automation Tests, Gameplay Debugger and Unreal Insights if editor MCP is unavailable. Reproduce scalability and shader compilation on target packages, not editor-only settings.
