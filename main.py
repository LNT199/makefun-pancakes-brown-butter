"""Print the recipe for brown butter buttermilk pancakes and save it when possible."""

from pathlib import Path

ENTRY = "Mix 200g flour, 2 tsp baking powder, ½ tsp soda; fold in 300ml buttermilk (2:3), 1 egg, 30g brown butter until lumpy; rest 10 min, fry medium-low, flip when bubbles pop, edges set; finish flaky salt."

if __name__ == "__main__":
    print(ENTRY)
    try:
        Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass
