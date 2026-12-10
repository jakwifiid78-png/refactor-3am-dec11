# The 3 A.M. Refactor Commit Message
import os

LINE = "refactor: removed the 2019 'temporary' folder — it was load-bearing, but the architecture is finally honest."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE)  # one line
