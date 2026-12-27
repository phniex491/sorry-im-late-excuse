#!/usr/bin/env python3
"""Write one excuse line (<=160 chars) to /output/entry.txt for the make.fun contest."""
import os

LINE = "Sorry for the late reply - I answered your message in my head, and my head forgot to tell my thumbs."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
