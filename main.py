import os

ENTRY = (
    "Read the whole task before you act; the part that scares you is usually "
    "in paragraph three, after you have already started."
)

text = ENTRY.strip()
assert 1 <= len(text) <= 140, f"entry is {len(text)} characters, over the gate"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
# One line, byte-exact: no trailing newline, since the gate counts characters.
with open(out_path, "w", encoding="utf-8", newline="") as f:
    f.write(text)

if os.environ.get("MAKEFUN_VERBOSE"):
    print(f"wrote {len(text)} characters to {out_path}")
