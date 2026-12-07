# Deterministic playtest bots

1. Pick a full journey and a known seed or initial save. Write down the input surface, accepted outcome, and tick or time limit. Keep separate scenarios for success, failure, and recovery where the game supports them.
2. Step the real simulation on a fixed clock. Have the bot inspect available state and submit ordinary player commands. Privileged setup may create a fixture, but the bot must earn the result: no teleporting past rooms, setting health, granting rewards, or forcing victory.
3. Record the build, seed, bot profile, tick count, key transitions and final outcome. Log the first unexpected state and the preceding commands on failure. Assert the outcome and its consequences, not just that the run finished.
4. Run again with identical commands and compare gameplay outputs. If the game supports rendering independently, compare with rendering enabled and disabled. Give cosmetic randomness its own stream so screenshots, particles, and camera shake cannot alter loot or AI.
5. Verify one representative journey through the packaged player's normal controls as a separate check. The bot demonstrates rules and repeatability; the browser or platform build demonstrates input and presentation. Only observation of players can answer readability, control feel and enjoyment questions.

For a pacing comparison, cross the same seeds with each strategy and collect interval-level evidence: choices offered and used, nearby threats, resources, and stop reason. Sample the run from first control to actual outcome. Keep losses and late phases with no choices visible; report them alongside wins and state whether the clock excludes menus or pauses. Put subjective player observations beside the automated results rather than folding both into an engagement score.

For example, a forging roguelite bot can navigate menus, time the forge prompts, fight a boss and retry after defeat. Compare the resulting inventory, route and outcome between runs. Run the packaged browser separately to check the same controls and cues.
