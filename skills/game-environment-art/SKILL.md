---
name: game-environment-art
description: Build terrain, modular architecture, foliage and storytelling that support navigation and fit render budgets.
license: MIT
---

# Build readable environments

Sort assets into navigational landmarks, interaction affordances and background filler. Start with a representative tile and traversal route. Use a modular kit with snapping/pivot rules and focal detail reserved for landmarks; mix instanced dressing without repeating recognizable landmarks. Choose collision and LOD from gameplay distance.

Inspect at player height under intended lighting. Remove decoration that hides interactables or paths. Test terrain/kit seams and vegetation overdraw from the worst view, rather than judging a fly-through.

For distant vegetation or porous scenery, mark which silhouettes must remain legible as landmarks. Set LOD bands in projected pixels and check at eye height, overhead and through zoom. Keep the source mesh for camera angles where the impostor cannot preserve the landmark; use the cutout impostor procedure in `game-shaders` for bake and coverage checks.

Finish with a verified route, visual examples of landmarks and variation, and measured representative/worst-case cost within target budgets.
