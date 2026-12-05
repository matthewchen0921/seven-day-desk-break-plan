"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine a day, five minutes or less, no equipment,
with stretches, eye rest, posture work and a breathing reset each day.
"""

import os

# Each day below is one 5-minute routine: three named moves with exact
# counts and hold times, then the shared eye-rest and breathing close.
TEXT = """Seven-Day Desk-Break Plan: 5 min a day, no equipment, at your desk. Do it at 10:30 or 15:00.

D1 Neck & shoulders: chin tucks x10 (hold 3s), neck circles x5 each way, shoulder rolls x10 back.
D2 Chest & upper back: shoulder-blade squeezes x10 (hold 5s), hands behind back, lift gently x5 (5s), seated side bends x5 each side (5s).
D3 Eyes & jaw: slow eye circles x5 each way, look far then near x5, jaw: open wide x5 (hold 3s).
D4 Lower back & hips: seated twists x5 a side (5s), knee lifts x10 alternating, ankle circles x10 each foot.
D5 Wrists & hands: wrist circles x10 each way, finger spreads x10 (hold 3s), forearm stretch x2 a side (10s).
D6 Posture reset: sit tall, chin tucks x10 (3s), blade squeezes x10 (5s), stand, reach overhead x5 (5s).
D7 Full reset: one minute each of your favourites from D1, D4 and D5, then breathe slow and easy.

Each day ends: eyes — gaze 20 ft away 20 s; breathing — 4 slow breaths, in 4 s, out 6 s. Move gently, never force a stretch; stop if anything hurts."""

# The sealed gate wants 1 to 1000 UTF-8 characters, not only whitespace.
assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} chars"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
