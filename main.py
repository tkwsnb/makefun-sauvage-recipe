from pathlib import Path

RECIPE_TEXT = (
    "SAUVAGE AT HOME (inspired-by, about 15% parfum). In a glass bottle combine: "
    "bergamot 24 drops, Sichuan pepper 6, lavender 14, star anise 4, nutmeg 3, "
    "geranium 5, patchouli 5, vetiver 4, vanilla 6, ambroxan (10% in DPG) 20 drops. "
    "Top up with 30 ml perfumer's alcohol (96%), cap and shake. Macerate 3 weeks in a "
    "dark cupboard, shaking every few days; the peppery top softens and the ambroxan "
    "base rounds out. Rest 1 more week, then filter through a coffee filter into a "
    "spray bottle. That dilution lands near a 15% eau de parfum; for a lighter wear, "
    "cut with 10 ml more alcohol."
)

SAFETY_TEXT = (
    "Safety: alcohol is flammable, so blend away from flame with ventilation; "
    "patch-test on the inner elbow and wait 24 hours; keep off broken skin and "
    "store cool, dark, away from children."
)

ENTRY = " ".join((RECIPE_TEXT, SAFETY_TEXT))

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
