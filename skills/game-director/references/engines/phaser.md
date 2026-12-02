# Phaser

Identify installed `phaser` package and renderer config, scene boot order, and Arcade Physics versus Matter. Check docs for the installed major/minor; plugins and renderer settings are version-sensitive. Use scene shutdown to detach listeners/timers, and check scaling, pointer coordinates, and asset packs after scene restart. Canvas and WebGL have differing pipelines; test supported renderers explicitly. Fallback to browser console/Playwright and game-owned state diagnostics where no engine MCP exists.
