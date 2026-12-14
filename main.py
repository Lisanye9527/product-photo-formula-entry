import os

FORMULA = (
    "FORMULA: Square 1:1 studio e-commerce photo of [PRODUCT+FINISH] on "
    "[SURFACE], centered, 70% of frame. Camera [ANGLE: 30° above, "
    "three-quarter view], [LENS: 85mm, f/8, sharp label]. "
    "[LIGHTING: 5500K softbox 45° upper-left, bounce card right, "
    "faint rim light, soft shadow]. [BACKGROUND: seamless matte COLOR, "
    "soft gradient]. [STYLE: premium catalog, photorealistic, "
    "true color, no hands/props/text]."
)

EXAMPLE = (
    "EXAMPLE: Square 1:1 studio e-commerce photo of a sage-green ceramic "
    "mug on pale oak, centered, 70% of frame. Camera 30° above, "
    "three-quarter view, 85mm, f/8, sharp label. 5500K softbox "
    "45° upper-left, bounce card right, faint rim light, soft shadow. "
    "Seamless matte cream, soft gradient. Premium catalog, "
    "photorealistic, true color, no hands/props/text."
)

ENTRY = FORMULA + "\n" + EXAMPLE
SLOTS = ("[PRODUCT", "[SURFACE]", "[ANGLE:", "[LENS:", "[LIGHTING:",
         "[BACKGROUND:", "[STYLE:")


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    for slot in SLOTS:
        assert slot in FORMULA, slot
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(path, len(text), "chars", len(text.split()), "words")


if __name__ == "__main__":
    main()
