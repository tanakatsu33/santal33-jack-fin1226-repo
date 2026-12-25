import os
from pathlib import Path


ENTRY = """SANTAL-STYLE WOODY PERFUME, 100g BATCH
Weigh everything on a 0.1g kitchen scale into a dark glass bottle:
Perfumer's alcohol 68g; sandalwood oil 10g; cedarwood oil 6g; papyrus (cypriol) oil 4g; iris (orris) tincture 4g; leather accord 3g; ambroxan crystals 2g; cardamom oil 2g; violet leaf absolute 1g. Total: 100g.
1) Add the ambroxan to the alcohol first; swirl in warm water bath until fully dissolved.
2) Stir in sandalwood, cedarwood and papyrus. 3) Add iris, leather, cardamom and violet leaf last, a little at a time, sniffing between additions.
4) Cap, shake 10 seconds, and macerate in a cool dark cupboard for 14 days, shaking once daily.
5) Cure 2 more weeks untouched (4 weeks total), filter through a coffee filter, then bottle.
SAFETY: Patch test first — one drop on the inner elbow, wait 24 hours. If redness, itching or burning occurs, do not use. Never apply to broken skin, keep away from eyes, children and flames, and stop use if irritation develops."""


def main():
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("Entry must contain 1..1000 characters and not be whitespace-only")
    if ENTRY.endswith(("\n", "\r")):
        raise ValueError("Entry must not have a trailing newline")
    # Check the exact supplied payload before creating output files.
    payload = ENTRY.encode("utf-8")
    if len(ENTRY) != 970 or len(payload) != 972:
        raise ValueError("Entry must be exactly 970 characters and 972 UTF-8 bytes")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
