"""Other Coat Pocket.

Writes one original line, spoken by a phone at 3% battery as it dies,
to /output/entry.txt. The line was picked from twelve candidates by
elimination: a deathbed speech whose grand payoff is pocket-patting
farce, revised twice for premise-first pacing and an exasperated kicker.
"""

CANDIDATES = [
    # Owner is the joke, phone barely is.
    "At 3%, I'm not dying — I'm finally matching your energy after lunch.",
    # Three beats, last one muddy.
    "Tell my charger I waited, tell your alarms I tried, tell the group "
    "chat nothing — it'll find out.",
    # Vivid, camera angle well-trodden. Runner-up.
    "At 3%, I have enough left for one photo of your panic and no flash.",
    # Specific and true, reads long.
    "My last 3% will not be spent proving the Wi-Fi password you swore "
    "you'd remember.",
    # Charming image, mild punch.
    "At 3%, even my notifications are whispering, 'save yourself.'",
    # Search-history trope.
    "I survived your 4 a.m. searches; don't let a missing cable be my ending.",
    # Dilemma works, dignity is vague.
    "At 3%, I'm choosing between your map and your dignity — good luck.",
    # Sharp dilemma, instantly clear. Runner-up.
    "At 3%, I can get you home or keep your secrets; choose before I "
    "choose for you.",
    # Meta and clean, but obvious.
    "At 3%, even my low-battery warning is asking for a low-battery warning.",
    # Nice roll call, flat ending.
    "Tell the flashlight it was brave, the camera it was vain, and you — "
    "charge me.",
    # Seasonal, weak phone voice.
    "I have 3% left, still more commitment than your New Year's "
    "resolutions showed.",
    # Winner: deathbed framing, specific picture, exasperated kicker.
    "At 3%, my last words: the charger is in your other coat pocket — "
    "yes, that coat.",
]


def main() -> None:
    line = CANDIDATES[11]
    assert 1 <= len(line) <= 140, len(line)
    # The grader hands us /output, but create it if a bare run does not.
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
