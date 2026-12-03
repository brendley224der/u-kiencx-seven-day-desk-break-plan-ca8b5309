"""Seven-Day Desk-Break Plan (make.fun bounty).

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt. Pure standard library, deterministic output.
"""

import os

PLAN = (
    "Seven-Day Desk-Break Plan: 5 min a day, no equipment, at your desk. "
    "Move gently; stop if it hurts.\n"
    "Day 1, 10:30 Eyes & neck: gaze 20 ft away 20 sec; blink x10; "
    "shoulder rolls x10; chin tucks x5 (5 sec). Breathe in 4, out 6, x4.\n"
    "Day 2, 11:00 Shoulders: rolls x10 each way; hands clasped behind back, "
    "lift 10 sec x3; squeeze shoulder blades, hold 5 sec x5. Breathe x4.\n"
    "Day 3, 14:00 Back: twist left, hold 10 sec, then right; arch upper back, "
    "hold 5 sec x3; stand, lean back, hold 5 sec x3. Breathe x4.\n"
    "Day 4, 10:30 Legs: seated marches x10 each leg; ankle circles x10; "
    "calf raises x10; straighten each knee, hold 5 sec x5. Breathe x4.\n"
    "Day 5, 15:00 Eyes & posture: gaze 20 ft away 1 min; "
    "sit tall, ears over shoulders, hold 30 sec. Breathe in 4, out 6, x4.\n"
    "Day 6, 11:00 Wrists: prayer stretch x3, reverse prayer x3 (10 sec); "
    "fist, spread fingers x10; wrist circles x10. Breathe x4.\n"
    "Day 7, 14:30 Full reset: best move of each day, 30 sec; stand tall, "
    "reach arms up, hold 10 sec; breathe in 4, out 6, x6."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
