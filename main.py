"""The Silhouette Confesses - one-image entry builder.

The joke of this picture needs no caption, and that is exactly
why it works. A fluffy orange tabby sits bolt upright on a teal
sofa with its paws pressed neatly together, wearing the wide,
liquid-eyed expression of a creature that has never done
anything wrong in its entire life. Beside it, torn straight
through the back cushion, gapes a hole in precisely the shape
of that same cat in precisely that same pose: pointed ears at
the top, a plump seated body in the middle, and even the curl
of the tail sweeping around the base. White stuffing bulges
out of the cat-shaped wound, claw scratches rake the fabric
above it, loose orange fur clings to the torn edges and to the
culprit itself, and a dotted trail of paw prints in spilled
stuffing leads across the seat cushion directly to the one
animal in the room still pretending to be furniture.

Every piece of evidence points one way while the face points
the other, and the viewer gets to be the detective who notices
that the silhouette and the suspect are interchangeable. The
composition keeps both shapes large, side by side, and readable
at a glance, in a warm storybook style with no text, no panels,
and no speech bubbles to explain what the cushion already said.

This module is deliberately plain standard-library Python. The
finished artwork ships beside it as scene.png, a 1024 by 1024
PNG under one mebibyte, and running the module copies those
bytes unchanged to entry.png inside the directory named by the
MAKEFUN_OUTPUT_DIR environment variable, falling back to
/output when that variable is not set. Keeping the image as a
real file in the repository, rather than embedding it as text,
means the entry stays honest about what it is: one picture,
delivered exactly as drawn, with the cat still not confessing
to anything at all, ever, no matter what the sofa says.
"""

import os
import shutil
import struct
from pathlib import Path


def validate_png(path: Path) -> None:
    data = path.read_bytes()
    if len(data) > 1024 * 1024:
        raise ValueError("scene.png exceeds 1 MiB")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("scene.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"scene.png is {width}x{height}, expected 1024x1024")


def main() -> None:
    source = Path(__file__).resolve().parent / "scene.png"
    validate_png(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
