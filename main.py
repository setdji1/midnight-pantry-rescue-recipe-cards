"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt."""
import os

ENTRY = """CHILI-CRISP TUNA PASTA - serves 1, 12 min, 1 pot + 1 pan
Fridge bare, cupboard has a tin of tuna? This is dinner.

INGREDIENTS
100g spaghetti (or any pasta); 80-100g tin tuna in oil, oil kept
2 tbsp tuna oil + 1 tbsp olive oil; 2 garlic cloves, sliced thin
1/2 tsp chili flakes; 3 tbsp stale breadcrumbs/crushed crackers
1 tsp soy sauce; 1 tsp vinegar or lemon juice; salt, black pepper

METHOD
1. Boil pasta in well-salted water; save 150ml water, drain 1 min early.
2. Meanwhile medium heat: fry crumbs in 1 tbsp tuna oil 2-3 min till golden; plate them.
3. Same pan, low heat: rest of oil + garlic + chili, 90 sec, pale gold only.
4. Add pasta + 100ml pasta water + soy; toss hard 1 min till glossy, just tender.
5. OFF heat: fold in tuna in big flakes + vinegar + pepper; splash water if dry.

PRO TIP: Never fry the tuna - off-heat it stays silky, not dry and fishy. Crumbs go on last so they stay crunchy, not soggy.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
