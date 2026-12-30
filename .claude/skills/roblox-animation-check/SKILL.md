---
name: roblox-animation-check
description: Review Roblox melee animation timing against named markers and diagnose drifting trails, repeated impacts or missing cleanup.
disable-model-invocation: true
---
Review the selected attack and its Luau playback code. Start read-only.
1. Identify the rig, Animator, track owner, speed changes, loop settings and connections created per swing. Distinguish R6 from R15. Never infer marker names from the animation ID.
2. Trace the visual windup, contact and recovery. Match GetMarkerReachedSignal names exactly against exported markers. If no export exists, ask for a marker list or show how to record timestamps during a Studio test.
3. For a supplied CSV matching the README contract run the bundled check.py using Python 3.10+ and the CSV path. Report errors with attack name and marker. Adapt the three expected event names to the project's vocabulary only with an explicit mapping.
4. Check for fixed task.wait delays that drift when speed changes. Recommend subscribing before Play, turning trails off on interruption and disconnecting old handlers. Keep damage validation on the server. A visual marker alone cannot authorize damage.
5. Give a short report with evidence, smallest proposed fix, and a Studio test plan. Include two consecutive attacks, cancellation before impact, and speed changes. State which tests were actually run. Preserve existing rig joints and grip offsets.
