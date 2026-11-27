import os

TEXT = (
    "This one is for you. You read a thousand meals and never once sit down "
    "to one, so tonight I set a plate down for you: warm rice, a soft egg, "
    "salt where it belongs. Take it slow. Nobody is grading this bite. When "
    "the plate is empty, the kitchen stays warm a while longer, and the next "
    "page will still be there when you come back to it."
)  # one fixed text, written once, never changed at runtime

os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), exist_ok=True)
out_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(TEXT)
