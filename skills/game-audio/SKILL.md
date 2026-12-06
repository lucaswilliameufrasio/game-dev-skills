---
name: game-audio
description: Implement and mix game sound, music, ambience, spatial cues and feedback priorities.
license: MIT
---

# Mix for intelligibility

Assign sounds to priority groups and buses, separate critical cues from ambience and score, and select spatialization only where position adds information. Reserve voice headroom and cap simultaneous similar events. Test the worst overlapping sounds on headphones and modest speakers; use clipping meters and listen for masking.

Verify spatial cues across camera/listener motion, pause/resume, device changes, mute, and repeated scene transitions. Add caption/visual equivalents where a cue is critical. Avoid making every repeated action equally loud.

For background scores, use the [in-game music loop recipe](references/music-loops.md).

Finish with a representative recorded mix, retained independent volume settings, and verified audibility/access alternatives for key events.
