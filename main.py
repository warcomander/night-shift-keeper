"""Night Shift Keeper — one square image entry.

Writes the bundled 1024x1024 JPEG to /output/entry.png.
The image shows a giant sleepy penguin on the night shift beside a
tiny red-and-white lighthouse, yawning over a mug of coffee while
one flipper keeps the lamp beam shining for a small seal in a boat.
"""

import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("night-shift-keeper.jpg")
DESTINATION = Path("/output/entry.png")


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"bundled image missing: {SOURCE}")
    header = SOURCE.read_bytes()[:3]
    if header != b"\xff\xd8\xff":
        raise ValueError(f"bundled image is not a JPEG: {header!r}")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    written = DESTINATION.stat().st_size
    if written != SOURCE.stat().st_size:
        raise IOError(f"short write: {written} bytes")
    print(f"wrote {DESTINATION} ({written} bytes)")


if __name__ == "__main__":
    main()
