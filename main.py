"""Entry for the make.fun Good Girl-inspired kitchen perfumery competition."""
import os

ENTRY = """Good Girl-inspired kitchen perfume (30 g bottle, about 15%): perfumer's alcohol 25.5 g; almond 0.45 g, coffee 0.65 g, tuberose 0.90 g, jasmine sambac 0.75 g, tonka bean 0.60 g, cacao 0.50 g, vanilla 0.65 g (fragrance oils/absolutes). Beginner steps: weigh the oils into a clean glass bottle, add the alcohol, cap and shake 30 seconds. Macerate in a cool, dark place for 2-4 weeks, shaking daily the first week; it deepens as it cures. Patch-test a drop on the inner elbow and wait 24 hours before wearing; stop if irritated, and keep away from eyes and flames."""


def main():
    assert ENTRY.strip(), "entry must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
