import os

ENTRY = """Brown-Butter Vanilla Donuts (12)
Dough: 500g bread flour, 240ml warm milk (40°C), 7g instant yeast, 50g sugar, 8g salt, 1 egg, 60g soft butter, 1 tsp vanilla, 1/4 tsp nutmeg. Oil for frying.
1. Whisk milk, yeast, sugar; rest 5 min until foamy. Add flour, salt, egg, vanilla, nutmeg; mix to a shaggy dough.
2. Knead 8 min, adding butter a spoonful at a time, until smooth, elastic and slightly tacky. Cover; rise 60 min, until doubled.
3. Roll on floured surface to 12mm thick. Cut 8cm rings with 3cm holes. Place on floured parchment squares; cover, proof 30-40 min until puffy and a fingertip dent springs back slowly.
4. Heat 5cm neutral oil to 175°C. Lower in 3 at a time on parchment, pull paper out with tongs, fry 60-75 seconds per side until deep golden. Drain on a rack 5 min.
Glaze: melt 60g butter until amber and nutty, 3-4 min; whisk with 200g icing sugar, 45ml milk, 1 tsp vanilla, pinch of salt until pourable.
5. Dip warm tops in glaze, let excess drip, set 10 min. Eat same day."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
