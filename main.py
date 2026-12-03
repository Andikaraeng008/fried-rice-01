# Entry is 989 characters, inside the 1-1000 gate, no em dash anywhere.
"""The Seriously Upgraded Fried Rice Recipe.

Writes the complete crispy-crust fried rice recipe to /output/entry.txt.
"""
import os

RECIPE = """CRISPY-CRUST FRIED RICE, serves 2. Rice: 400 g cold day-old jasmine. Sauce: 1 tbsp light soy, 1 tbsp kecap manis, 1 tsp fish sauce, 1 tsp sesame oil. Protein: 2 lap cheong, diced (80 g). Egg: 2, beaten. Vegetables: 100 g peas and carrots, 3 spring onions, sliced. Aromatics: 4 garlic cloves, minced, 1 tsp grated ginger, 1 tbsp chilli crisp.

Heat 1 tbsp oil in a wok until smoking. Fry lap cheong 2 minutes; remove. Fry garlic, ginger, white onion parts 30 seconds. Push aside; scramble egg 40 seconds into ribbons. Add rice, press flat, leave 2 minutes until a golden crust forms. Drizzle sauce around the wok edge, then toss hard 2 minutes. Fold in peas, carrots, chilli crisp, green tops; cook 1 minute.

VARIATIONS: 1) Swap lap cheong for 120 g prawns. 2) Stir in 100 g kimchi with the rice.
TIPS: 1) Use cold day-old rice; warm rice steams and clumps. 2) Never stir while the crust forms; patience makes the crunch. 3) Sauce on the hot wok wall, never on the rice, or it turns soggy."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
