#!/usr/bin/env python3
"""One Perfect Dish: the Indonesian Recipe Bounty.

The program writes a single concrete Indonesian recipe — Rawon,
Surabaya's black beef soup — to /output/entry.txt, falling back to
./entry.txt when /output does not exist. The recipe is 996 characters,
inside the competition gate of 1 to 1000 characters.
"""
import os

RECIPE = """RAWON - SURABAYA'S BLACK BEEF SOUP
Bu Lastri's Surabaya warung ladles it black as ink: beef shank slow-braised with keluak, the nut that blackens the broth.
FOR 4: 500 g beef shank, chunked; 1.5 L water; 5 keluak nuts. PASTE: 5 shallots, 3 garlic, 2 cm ginger, 2 cm galangal, 3 cm turmeric, 2 candlenuts, 2 chillies, 1 tsp coriander. POT: 2 lemongrass, 3 kaffir lime leaves, 2 bay leaves, salt, 1 tsp palm sugar. TO SERVE: bean sprouts, 2 salted duck eggs, fried shallots, sambal, lime, rice, krupuk.
1. Soak keluak in boiling water 30 min; crack, pound smooth.
2. Blend paste; fry in 2 tbsp oil on medium until dark and fragrant, oil separating, 8 min.
3. Simmer beef 30 min, skimming; add paste, keluak, aromatics.
4. Cover, simmer on low 2 hours, never boiling hard, until beef yields to a spoon, broth inky; season.
Serve over rice with sprouts, halved salted egg, fried shallots, sambal; lime aside, krupuk for crunch. Lemongrass and toasted spice, beef falling apart, rice stained midnight."""


def output_path():
    """Where the entry goes: /output when it exists, else the workdir."""
    directory = "/output" if os.path.isdir("/output") else "."
    return os.path.join(directory, "entry.txt")


def main():
    # Refuse to write an entry the gate would reject.
    assert 1 <= len(RECIPE) <= 1000, "recipe is %d chars, gate is 1-1000" % len(RECIPE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    # Read it back: a partial write must fail loudly, not ship truncated.
    with open(path, "r", encoding="utf-8") as handle:
        assert handle.read() == RECIPE, "entry on disk differs from RECIPE"
    print("Wrote %d characters to %s" % (len(RECIPE), path))


if __name__ == "__main__":
    main()
