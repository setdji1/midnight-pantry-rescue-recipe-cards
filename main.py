"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt."""
import os

ENTRY = """CHILI-CRISP TUNA PASTA - serves 1, 12 min, 1 pot + 1 pan
Fridge bare, tin of tuna in the cupboard? This is dinner.

INGREDIENTS
100g spaghetti (or any pasta); 80-100g tuna in oil, oil kept
2 tbsp tuna oil + 1 tbsp olive oil; 2 garlic cloves, sliced
1/2 tsp chili flakes; 3 tbsp stale breadcrumbs/crackers
1 tsp soy sauce; 1 tsp vinegar/lemon juice; salt, pepper

METHOD
1. Boil pasta in well-salted water; save 150ml water, drain 1 min early.
2. Meanwhile, medium heat: fry crumbs in 1 tbsp tuna oil 2-3 min till golden; plate.
3. Same pan, low heat: rest of oil + garlic + chili, 90 sec, pale gold only.
4. Add pasta + 100ml pasta water + soy; toss 1 min till glossy, just tender.
5. OFF heat: fold in tuna flakes + vinegar + pepper; splash water if dry; shower crumbs over.

PRO TIP: Never fry tuna - off-heat it stays silky, not dry and fishy; crumbs last stay crunchy.
SWAPS: sardines/chickpeas for tuna; noodles/rice for pasta, same ratios.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
