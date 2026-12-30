# Roblox Animation Check

A Claude Code skill and offline CSV validator for single-hit Roblox melee animations. Useful when a sword trail stays on after cancellation or appears late at different playback speeds.

## Try it locally

Run from the repository root with Python 3.10 or later. No dependencies or network access required.

    python .claude/skills/roblox-animation-check/check.py example.csv

Copy the folder .claude/skills/roblox-animation-check into the same location in your own project. Invoke /roblox-animation-check in Claude Code with the path to your attack script and optional CSV.

## Input and scope

Manually copy marker times in seconds from the animation timeline into example.csv. Use one unique attack label per swing. Each attack must have exactly one TrailOn, Impact and TrailOff, in strictly increasing time order. Other named markers are allowed. Exit code 0 means the supplied timings passed. Change Impact to 0.50 in the sample to see a failure.

This is a proposed convention for single-hit attacks. Multi-hit animations need a different contract. The checker cannot read Roblox assets, inspect rig geometry or verify live damage timing. Test actual playback in Studio.

## Contributing

Include a minimal synthetic CSV and the expected result with any issue. Keep private assets and game source out of reports.

Run the sample and six negative checks with python test_markers.py.
