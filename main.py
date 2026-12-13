import os

TEXT = """DIY 'Coco Daydream' - original inspired-by blend (not the commercial formula)
Makes ~30 ml.

You need: 30 ml perfumer's alcohol (or 190-proof vodka), glass spray bottle, pipettes.

Oils (essential/fragrance oils, easy to buy):
Base: 8 drops patchouli, 5 vetiver, 10 vanilla, 10 white musk fragrance oil
Heart: 8 rose, 6 jasmine, 6 lychee fragrance oil
Top: 8 sweet orange (Sicilian orange type), 8 bergamot

Method:
1. Pour alcohol into bottle.
2. Add base oils, swirl gently.
3. Add heart oils, swirl.
4. Add top oils last, cap, shake 10 seconds.
5. Rest 7-10 days in a cool dark place, shaking daily. Test on paper after day 3; tune with 1-2 drops orange or musk.

Safety: patch test on inner arm, dilute if irritating, keep from flame and eyes.
"""


def main():
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 800, f"length {len(text)} out of range"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("out", exist_ok=True)
        out_path = "out/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
