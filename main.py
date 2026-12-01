import os

ENTRY = """SESAME CHILLI-CRISP NOODLES

Broth: 1 tbsp chilli crisp, 1 tsp sesame oil, 1 tsp rice vinegar, 1 tsp soy sauce, half the seasoning sachet.
Protein: 1 egg, dropped in and swirled 30 seconds; 80 g sliced chicken, fried 2 min a side.
Veg: 50 g shredded cabbage, 30 g sliced spring onion, a handful of frozen peas.
Toppings: 1 tsp toasted sesame seeds, 1 tsp crispy fried shallots.

Cook: boil 450 ml water; noodles 2 min on high. Stir in chilli crisp, sesame oil, vinegar, soy and half the sachet; simmer 1 min. Egg, peas and cabbage in for the last 30 seconds. Bowl up, top and eat at once.

Variations: (1) swap chilli crisp for 1 tbsp peanut butter + juice of half a lime, a satay bowl; (2) swap chicken for tinned tuna + 2 tbsp sweetcorn, skip the sesame oil.

Tips: (1) half the sachet only, chilli crisp and soy carry the salt; (2) cook noodles 30 seconds short of pack time so they finish in the broth, not soggy; (3) egg last, eat at once, silky ribbons, never rubbery.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.strip() + "\n")

if __name__ == "__main__":
    main()
