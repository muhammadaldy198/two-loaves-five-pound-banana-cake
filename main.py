import os
# Two-loaf split: shallow pans set the centre before it can turn gummy.

TEXT = """Five Pounds, Two Loaves
Use 1 lb (454g) each: flour, soft butter, sugar, eggs (~9 large), very ripe black-speckled bananas; plus 2 tsp (8g) baking powder, 1 tsp (6g) salt, 2 tsp (10g) vanilla.
1. Oven 175°C/350°F; line two 9×5-inch loaves.
2. Beat butter+sugar 4 min, pale as whipped cream. Eggs in one by one + vanilla; if curdled, spoonful of flour.
3. Fork-mash bananas lumpy, stir in, fold flour, baking powder, salt in 3 additions to last streak—stop.
4. Split batter evenly, into corners, level. Bake 55–65 min, swapping halfway, until tops spring back, edges pull away, skewer moist crumbs, not wet batter. Cool 15 min; turn out: buttery crumb, vanilla perfume.
Variations: (1) 150g dark-chocolate + 1 tsp (2g) espresso; (2) 80g demerara + 60g pecans atop, crackly crust.
Tips: Moist—stop at last streak; shallow loaves set, centres never gum. Even rise—equal batter + swap beat hot spots; room-temp eggs lift evenly. Banana—mashed never blended; lumps bake jammy, tasting purely of banana."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
