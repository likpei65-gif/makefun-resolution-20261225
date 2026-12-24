import os
line = "Resolution: no phone in bed. Broke it at 12:01 a.m. Googling whether resolutions count before sunrise."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
