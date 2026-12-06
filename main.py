"""Indonesia in one line: promote Indonesia to the world."""
import os

LINE = "Indonesia: where sunrise over Bromo, lunch of rendang in Padang, and sunset surf in Bali all fit in one day - come hungry, leave planning your return."

out = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
