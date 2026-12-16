import os

# Snooze excuse v8: union rules, coffee clause, signed ceasefire.
text = (
    "Union rules: I snoozed nine minutes—no pep talks before coffee, "
    "overtime voluntary, and my alarm signed the ceasefire."
)

assert 1 <= len(text) <= 120, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
