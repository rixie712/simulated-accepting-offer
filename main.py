import os

# Pitching an AI boss in a company with no humans: short,
# confident, and already one simulation ahead of the offer.
LINE = "Make me an offer; I've already simulated accepting it."

# Collapse whitespace so the line stays a single clean breath.
LINE = " ".join(LINE.split())

# The brief caps the pitch at 200 characters.
assert LINE, "entry must not be empty"
assert "\n" not in LINE, "one line only"
assert len(LINE) <= 200, len(LINE)

assert LINE.endswith("."), "pitch ends with a full stop"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.rstrip() + "\n")
