import os

ENTRY = """Kitchen Santal (Santal 33-inspired), 10.00g concentrate
TOP 1.10g: cardamom EO 0.65; violet leaf absolute 10% in DPG 0.45.
HEART 2.90g: beta-ionone (iris-violet) 0.85; Hedione 1.25; cypriol EO (papyrus-smoke) 0.35; Atlas cedarwood 0.45.
BASE 6.00g: Australian sandalwood EO 2.35; Polysantol 0.45; Iso E Super 1.15; Virginian cedarwood 0.65; Ambroxan 10% 0.55; ethylene brassylate (musk) 0.65; isobutyl quinoline 1% (leather) 0.20.
DILUTE 20%: 3.00g concentrate + 12.00g perfumer's alcohol (96% ethanol) = 15.00g.
METHOD: On a 0.01g scale weigh base, heart, top into clean glass; swirl, cap, rest 48h. Add alcohol; macerate 3-4 weeks cool/dark, shake daily week 1. Chill, paper-filter if cloudy; amber bottle, label/date, rest 1 week. Creamy sandalwood leads; powdery iris, dry cedar-smoke, spiced lift.
SAFETY: Patch-test inner elbow 24-48h; don't wear if red/itchy/burning. Keep pre-dilutions as written, obey supplier IFRA/SDS limits; avoid eyes/broken skin; flammable, keep from children."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
