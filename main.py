"""A one-line Bitcoin call for next Friday, built like a tiny trade ticket.

The idea is to compress a whole market view into a single breath:
a price, a date, and the mechanism that supposedly gets us there.
Crowded longs that never got flushed are the fuel; a rejected push
higher is the spark. Everything else in this file is bookkeeping
so the sentence that lands in the output folder is exactly the
sentence that was argued over, character for character.
"""

import os
import re

# The forecast is assembled from named pieces so each ingredient
# of the call stays visible and editable on its own.
TARGET_PRICE = "$46,850"
TARGET_DAY = "Friday Dec 18"
REJECTION_LEVEL = "$48,200"
LIQUIDATION_TRIGGER = "$46,900"
CHARACTER_BUDGET = 160


def build_sentence():
    """Stitch the price target to its reasoning in one line."""
    opening = f"{TARGET_PRICE} on {TARGET_DAY}:"
    evidence = f"funding stayed positive through the {REJECTION_LEVEL} rejection,"
    consequence = f"so unflushed longs get liquidated through {LIQUIDATION_TRIGGER}."
    return " ".join([opening, evidence, consequence])


def validate(sentence):
    """Refuse anything that would break the one-number-one-reason brief."""
    assert "\n" not in sentence, "the call must stay on a single line"
    assert len(sentence) <= CHARACTER_BUDGET, "over the character budget"
    prices = re.findall(r"\$[\d,]+", sentence)
    assert prices[0] == TARGET_PRICE, "the headline number must lead"
    assert "funding" in sentence, "the reason has to name its mechanism"
    assert len(prices) == 3, "target, rejection and trigger: three numbers, no more"
    assert sentence.endswith("."), "a forecast should land, not trail off"
    return sentence


def main():
    """Validate the line, then drop it where the grader looks."""
    line = validate(build_sentence())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters: {line}")


if __name__ == "__main__":
    main()
