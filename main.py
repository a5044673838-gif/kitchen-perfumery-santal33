"""Write the Santal 33 kitchen-table recipe entry to /output/entry.txt.

The entry is 971 characters including the final newline.
"""

import os

ENTRY = """Santal 33, Kitchen-Table Version (100 g batch)
Creamy sandalwood, powdery iris, soft leather.

Carrier:
Perfumer's alcohol (190-proof ethanol): 78.0 g
Aroma materials:
Sandalwood oil: 7.0 g
Cedarwood oil: 4.5 g
Ambrox (ambroxide): 3.5 g
Iris (orris) butter, 15% dilution: 2.5 g
Papyrus (cypriol) oil: 1.5 g
Leather accord: 1.2 g
Cardamom oil: 1.0 g
Violet leaf absolute, 10% dilution: 0.8 g
Total: 100.0 g

Steps:
1. Weigh the alcohol into a clean glass bottle on a 0.1 g scale.
2. Add sandalwood, cedar, ambrox, iris, papyrus, leather, cardamom, then violet, weighing each.
3. Cap, label with the date, and shake 1 minute until clear.
4. Cure (macerate) 4 weeks in a dark, cool cupboard; shake daily week one, then weekly.
5. Decant into a spray bottle, leaving any sediment behind.

Safety: Patch test first. Spray a small patch inside your elbow, wait 24 hours, and do not use it if you get redness, itching, or burning. Keep away from eyes and flames; do not ingest.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
