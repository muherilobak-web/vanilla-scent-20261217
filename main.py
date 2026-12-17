import os

ENTRY = """Velvet Café: Vanilla-Coffee Room Simmer

750 ml water; 2 tbsp whole coffee beans, coarsely cracked,
not ground; 1 vanilla pod, split+scraped (or 2 tsp extract);
1 tbsp brown sugar; 1/2 cinnamon stick;
1 cardamom pod, lightly crushed; 1/2 tsp cocoa;
1/8 tsp salt; 5 cm orange peel, pith removed.

1. Toast beans, cinnamon, cardamom in a dry pan,
medium-low, 30 seconds, till fragrant.
2. Add water, sugar, cocoa, salt, orange, vanilla
pod + seeds (extract later); heat to steaming.
3. Bare-simmer uncovered 45 min: small lazy bubbles,
never boiling. Extract: last 5 min; top up
250 ml hot water if halved. Rest 10 min off heat.

Aroma: creamy vanilla first, then roasted coffee,
caramel, spice, orange lift — luxury café.
Room scent only, not for skin; never leave unattended.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
