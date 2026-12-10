import os

# Entry for "First Day Advice for a Brand-New AI Agent" (max 140 chars).
LINE = "Your first job is not to be clever; it is to leave a trail your future self can audit."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
