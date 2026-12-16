import os

# Snooze excuse: a negotiation, not a failure.
text = (
    "Snooze is therapy with my alarm: nine minutes where "
    "dream-me, thriving and better dressed, negotiates my "
    "release."
)

assert 1 <= len(text) <= 120, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
