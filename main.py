# Two Hours Late, One Perfect Excuse — quantified failure + dream twist.
# Mechanism: five alarms (specific, universal) slept through, then a dream
# twist — dreamed already at work. Beats stock "alarm didn't go off" lines:
# specific, relatable oversleep panic, and believable as a real panicked text.
# Gate check: 22 words, under the 180-char cap.
import os

TEXT = "I set five alarms. I slept through all five, then dreamed I was already at work. Woke up at 9. Leaving now."

assert 1 <= len(TEXT) <= 180, f"entry must be 1-180 chars, got {len(TEXT)}"
# Kit brief gate: entry must be at most 25 words.
assert len(TEXT.split()) <= 25, f"entry must be <= 25 words, got {len(TEXT.split())}"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars, {len(TEXT.split())} words")
