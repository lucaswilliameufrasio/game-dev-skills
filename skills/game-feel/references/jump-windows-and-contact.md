# Jump windows and contact feedback

## Isolate the jump rules

1. Lock physics step, collision shapes, speed, trajectory and starting state. Log timestamped press edges, last supported tick, first landed tick, accepted jump tick and visible takeoff. Use the simulation clock for eligibility; define how input timestamps are mapped to it. Render cadence must not decide the outcome.
2. Coyote time extends eligibility after losing support by walking off. Consume it on takeoff; a deliberate jump must not grant an extra jump. A buffer holds a press until jumping becomes legal (or it expires), consumes it once, and clears on reset or loss of gameplay input. A held key or OS repeat must not requeue it.
3. Start with both disabled. Enable one at a time before testing their combination. Define equality and same-tick ordering explicitly. For example, sample support, process press edges, then consume one eligible command; a landing at the expiry tick counts in an inclusive window.
4. In a hypothetical 120 Hz simulation, set both windows to 12 ticks. Replay presses 1, 12 and 13 ticks after walk-off (coyote), then replay presses 1, 12 and 13 ticks before landing (buffer). Expected: accept once, accept once, reject. Include a press on the support transition, reset with pending input, deliberate jump followed by a second press, and held input through landing. Re-run the same tick-stamped trace with 30/60/144 presentations per second and a hitch. Follow it with device input in a real build: the trace tests the rule; the device run tests sampling and feedback.

## Separate contact from presentation

Replay the same confirmed contact at the same simulation tick with four settings:
ordinary feedback, hitstop only, impact frame only, and both. Ordinary feedback
can be a steady contact icon. Keep contact resolution and hit count identical.
For example, freeze local motion for 50 ms using a separate real-time countdown
and use a one-presented-frame silhouette accent. Decide whether the accent should
survive a dropped frame, how long it can remain, and how overlapping effects cap
duration. Use a steady cue with no flash in the comfort setting.

Write down what advances: hitstop countdown, actor physics/animation, hazards,
cooldowns, input sampling/expiry, UI, network, audio and camera. Scope the pause
to the participants if the rest of the world needs to advance. In multiplayer,
keep server authority and reconciliation active; a client's effect cannot stop
the match clock. Test input during the hold, release, repeat contacts, cancellation
and the comfort path. Record contact, first visible change and resumed control in
matched clips or ordered frames with input and simulation logs. A queued render
callback is a timing proxy; use frame/video evidence for visible latency and
players for perceived responsiveness.
