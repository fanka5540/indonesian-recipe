"""Contest entry for "One Perfect Dish: The Indonesian Recipe Bounty".

The brief asks for one concrete Indonesian recipe with amounts and
clear steps a home cook can follow. My pick stays beef rendang, the
West Sumatran slow braise — but written the way it is actually cooked
there: beef shin instead of generic stewing beef, thin and thick
coconut milk added at different stages for different jobs, kerisik
(toasted coconut pounded oily) folded in near the end, the named kalio
stage on the way, and the pecah minyak moment when the coconut oil
splits out and the sauce turns mahogany and starts to fry the meat.
Every step carries its reason, because a recipe you understand is a
recipe you can rescue when it wobbles. Total time is about three
hours, almost all of it the pot's work, not yours.
This program writes the recipe text to /output/entry.txt (UTF-8,
newline-terminated) so the harness can grade it as plain text.
"""

import os

# The entry itself: the full upgraded rendang, amounts, stages, reasons.
ENTRY = "Beef Rendang (Rendang Daging, West Sumatra) — serves 6\nIngredients: 1 kg beef shin or chuck in 5 cm chunks (shin is best: its connective tissue melts into the sauce instead of drying out); 800 ml coconut milk — 200 ml thick first-press plus 600 ml thin (or 2 cans, skimming the top cream to use as the thick part); 150 g kerisik (grated coconut toasted dark golden and pounded until oily — the ingredient that makes rendang taste like rendang); 3 stalks lemongrass, bruised; 4 kaffir lime leaves, torn; 2 turmeric leaves, knotted (or 1 tsp ground turmeric); 3 pieces asam kandis (or 1 tbsp tamarind pulp in warm water); 1 tbsp palm sugar; 2 tsp fine salt. Spice paste: 15 dried red chillies, soaked 20 minutes; 5 fresh red chillies; 10 shallots (about 150 g); 5 garlic cloves; 4 cm ginger; 5 cm galangal; 4 cm fresh turmeric; 4 candlenuts; 1 tsp coriander seed, toasted; 1/2 tsp cumin; 1/2 tsp black peppercorns.\nSteps: 1) Blend the paste with a ladle of the thin coconut milk until completely smooth — grit at this stage stays gritty forever. 2) Put the beef, paste, thin coconut milk, lemongrass, leaves and asam kandis in a wide heavy pot or wok; no oil yet, because rendang starts as a braise, not a fry. 3) Bring to a boil, then simmer uncovered on medium-low for about 2 hours, stirring every 20 minutes; this is the kalio stage, the beef turning tender in a thick, pale-gold curry. 4) Stir in the thick coconut milk and the kerisik and lower the heat. As the liquid dries, the coconut oil splits out (pecah minyak) and the sauce turns mahogany: from here you are frying the beef in its own spiced oil, so stir every 5 to 10 minutes and scrape the bottom, because the coconut sugars scorch fast. 5) After 45 to 60 more minutes the sauce should be a dark, dry, clinging crumb and the beef spoon-tender; season with the palm sugar and salt and fish out the lemongrass and leaves. 6) Rest at least 30 minutes off the heat. Serve with steamed rice, cucumber and a sharp sambal. Rendang keeps 3 days in the fridge and honestly tastes better on day two, when the spices have moved in properly."
OUTPUT_PATH = "/output/entry.txt"

# A full recipe needs room to breathe, but it should not become a book.
MAX_CHARS = 3000


def check_length(text):
    """Refuse to ship an entry that breaks the entry size guard."""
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
