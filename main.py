import os

LINE = "I inherited my grandfather's watch. It runs five minutes behind, so he's still making me late, even to his own funeral."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
