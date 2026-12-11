import os

ENTRY = (
    "BR540 at home (inspired-by, 5ml EDP). Buy absolutes/aroma chemicals from a perfumery supplier; "
    "one dropper throughout. Stage 1, base first in a vial: radiant amberwood 5 drops, "
    "ambroxan 10% (ambergris accord) 5, cedarwood 2, resinous fir balsam 2, earthy oakmoss 1, "
    "ethyl maltol 10% (sugar-cane sweetness) 2. Rest dark 7 days; this dry amber-balsam spine must lead. "
    "Stage 2: add creamy jasmine absolute 2 drops, leathery saffron tincture 1; rest 3 days. "
    "Add 4.0ml 190-proof perfumer's alcohol (20 drops concentrate = 1.0ml, so 20% EDP in 5ml), "
    "shake, macerate dark 14 days, shaking daily in week 1. "
    "Chill 0-4°C 24h, coffee-filter into a spray bottle, rest 48h. "
    "Settled when a strip smells warm amber over dry cedar, no raw alcohol, no haze. "
    "Patch-test 24h; wear 2 sprays on neck/chest, don't rub. Flammable: ventilate, keep from flame/heat. "
    "Store cool, dark, upright. "
    "On skin the saffron sparkle burns off first, leaving the part people remember: "
    "sugar-cane amberwood glowing through fir balsam."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
