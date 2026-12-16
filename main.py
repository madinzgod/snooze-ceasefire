import os

# Snooze excuse v11: alarm union, strike threat, coffee clause.
text = (
    "My alarm unionised and threatened a strike. Settlement: nine "
    "minutes, coffee before questions, immunity from walls."
)

assert 1 <= len(text) <= 120, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
