import os

LINE = "One star: the chef flambéed the chicken, the pan, and my will to live — I screamed through the entire tasting menu."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
