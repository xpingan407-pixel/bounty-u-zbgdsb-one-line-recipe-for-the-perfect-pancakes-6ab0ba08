import os

output_dir = "/output"  # sandbox root
os.makedirs(output_dir, exist_ok=True)

entry_text = "Whisk 1 cup flour, 1 tbsp sugar, 1 tsp baking powder, 1/2 tsp salt with 1 cup buttermilk and 1 egg, rest 10 min, pour on medium-low pan, flip when bubbles pop and edges dry, never press the stack."

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry_text)