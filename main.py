import os

# Snooze excuse v9: peace talks, treaty terms, immunity clause.
text = (
    "I didn't oversleep; I was in peace talks. My alarm demanded "
    "nine minutes, coffee first, and immunity from the wall."
)

assert 1 <= len(text) <= 120, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
