import os

# Snooze excuse v10: hostage negotiation, ransom paid in snooze.
text = (
    "I wasn't late; my alarm held me hostage. Ransom: nine minutes, "
    "coffee first, and immunity from the wall."
)

assert 1 <= len(text) <= 120, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
