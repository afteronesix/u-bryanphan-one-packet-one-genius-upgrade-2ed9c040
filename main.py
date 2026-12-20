"""Write the one-sentence instant-noodle upgrade to entry.txt.

Choice: peanut butter plus chili crisp whisked into the hot broth off
the heat — a real home-cook move (dan dan mian logic) that adds fat,
body and heat in one spoon, turning thin salty packet soup into a
glossy sauce that actually clings to the noodles. Deliciousness first,
practical second, vivid detail in the cling.
"""

import os

LINE = (
    "Whisk a spoon of peanut butter and chili crisp into the hot broth off "
    "the heat: salty packet soup becomes a glossy, nutty dan-dan sauce "
    "that clings to every noodle."
)


def main():
    # Guard the gate: one sentence, 1-180 characters, not only white space.
    assert 0 < len(LINE) <= 180 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
