import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Error 424 Failed Dependency: dinner depends on groceries, groceries depend on leaving, and leaving depends on clean pants.")
