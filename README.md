# Seven-Day Desk-Break Plan

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)

A seven-day desk-break plan for office workers, for the make.fun bounty
[u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309).

## What it is

`main.py` writes one short text (999 characters) to `/output/entry.txt`: a
day-by-day plan with one 5-minute routine per day, no equipment, at your
desk. Each day has a focus — neck and shoulders, chest and upper back,
eyes and jaw, lower back and hips, wrists and hands, posture reset, then a
full reset — with exact moves, counts and hold times, plus a time of day
(10:30 or 15:00). Every day closes with the same eye rest (gaze 20 ft away
for 20 s) and breathing reset (4 slow breaths, in 4 s, out 6 s), and a
safety line: move gently, never force a stretch, stop if anything hurts.

The plan is built to the judge's brief: safety of each movement first,
then specificity, then followability cold by a beginner, then how well it
eases real desk strain (eyes, posture, shoulders, back, breathing).

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

The script asserts the entry stays inside the 1–1000 character gate before
writing. No dependencies, no network, no input files. The plan is invented
and generic — nothing about any real person.
