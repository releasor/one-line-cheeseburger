import os
LINE = "Sear a thin salted patty hard, melt American cheese over it, and stack on a steamed bun with pickle, diced onion, ketchup and mustard."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
