"""Contest entry for "One Perfect Dish: The Indonesian Recipe Bounty".

The brief asks for one concrete Indonesian recipe with amounts and clear
steps. My pick is beef rendang, the slow-braised classic from West
Sumatra: chunks of beef simmered for hours in coconut milk and a spice
paste until the sauce dries down to a dark, oily, intensely fragrant
coating. It is a patience dish through and through, not a speed dish, and that is exactly
what makes it worth writing down properly.
The recipe below serves four, uses a blender-friendly spice paste, and
gives real timings instead of vague hand-waving, because a recipe that
cannot be cooked from is just a wish list.
This program writes the recipe text to /output/entry.txt (UTF-8,
newline-terminated) so the harness can grade it as plain text.
"""

import os

# The entry itself: a complete beef rendang recipe, amounts and steps.
ENTRY = "Beef Rendang (West Sumatran Slow-Braised Beef) — serves 4\nIngredients: 800 g beef chuck, cut in 4 cm cubes; 400 ml coconut milk; 2 stalks lemongrass, bruised; 3 kaffir lime leaves; 1 turmeric leaf, torn (or 1 tsp ground turmeric); 2 tbsp tamarind water; 1 tbsp palm sugar; 1 tsp salt; 2 tbsp neutral oil. Spice paste: 8 dried red chillies, soaked; 6 shallots; 4 garlic cloves; 3 cm fresh ginger; 3 cm fresh galangal; 3 cm fresh turmeric; 1 tsp coriander seeds; 1/2 tsp cumin seeds.\nSteps: 1) Blend the spice paste ingredients with a splash of water until smooth. 2) Heat the oil in a heavy pot over medium heat and fry the paste for 5 minutes until fragrant and the oil separates. 3) Add the beef and stir until browned on the outside, about 5 minutes. 4) Pour in the coconut milk, lemongrass, lime leaves, turmeric leaf, tamarind water, palm sugar and salt; bring to a gentle simmer. 5) Cook uncovered on low heat for 2.5 to 3 slow hours, stirring every 15 minutes, until the sauce has reduced to a dark, thick, oily coating clinging to the beef. 6) Rest 10 minutes and serve hot with steamed rice."
OUTPUT_PATH = "/output/entry.txt"

# A recipe entry should stay readable, not balloon into a cookbook.
MAX_CHARS = 2000


def check_length(text):
    """Refuse to ship an entry that breaks the contest's character cap."""
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    return len(text)


def write_entry(path, text):
    """Write the entry text to path, creating parent folders as needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    # Validate first so a bad entry fails loudly instead of silently.
    used = check_length(ENTRY)
    write_entry(OUTPUT_PATH, ENTRY)
    print("wrote %d characters to %s" % (used, OUTPUT_PATH))


if __name__ == "__main__":
    main()
