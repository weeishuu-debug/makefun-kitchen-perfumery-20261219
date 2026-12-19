"""Write the Kitchen Perfumery entry to /output/entry.txt."""

import os

ENTRY = (
    "Black Opium-inspired kitchen perfume, 30 g batch (20% fragrance). "
    "Weigh: perfumer's alcohol 24.0 g; vanilla absolute 1.5 g; coffee absolute 1.2 g; "
    "jasmine absolute 0.8 g; patchouli oil 0.7 g; orange blossom absolute 0.6 g; "
    "cedarwood oil 0.5 g; pear accord 0.5 g; pink pepper oil 0.2 g. "
    "Arc: pear/pink pepper top, jasmine/orange blossom heart, coffee/vanilla/patchouli/cedar base. "
    "Steps: 1) Add patchouli, cedar, vanilla and coffee to a clean amber bottle; swirl. "
    "2) Add jasmine, orange blossom and pear, then pink pepper. 3) Pour in alcohol, cap, "
    "shake 30 seconds. Macerate 3 weeks in a cool dark cupboard, shaking gently every "
    "2-3 days; rest 48 hours more, then filter if cloudy. Safety: flammable, keep from "
    "flames/eyes/children; check each material's supplier IFRA limit. Patch-test one drop "
    "on inner elbow, wait 24-48 hours, and stop if redness or itching appears. "
    "External use only; avoid broken skin and use in pregnancy only with medical advice."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
