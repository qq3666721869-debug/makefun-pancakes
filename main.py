import os

# One-line pancake recipe entry: writes the line to /output/entry.txt

line = "Whisk 180g flour, 2 tsp baking powder, 1/2 tsp soda, 1 Tbsp sugar, 1/2 tsp salt, 240ml buttermilk, 1 egg, 30g butter; rest 10 min, ladle unpressed on 180C pan, flip when bubbles hold."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
