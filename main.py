"""Entry for the make.fun bounty: One Image: A Friendly Robot Trying to Bake Bread.

The deliverable is robot-bread-entry.png (1024x1024): a flour-dusted friendly
robot proudly holding up a lopsided loaf of sourdough it just baked.
Running this file verifies the image exists and prints its basic facts.
"""

from pathlib import Path
import struct

IMAGE = Path(__file__).with_name("robot-bread-entry.png")


def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[:24]
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path.name} is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    if not IMAGE.exists():
        raise SystemExit(f"Missing entry image: {IMAGE.name}")
    width, height = png_size(IMAGE)
    print(f"Entry image: {IMAGE.name} ({width}x{height}, {IMAGE.stat().st_size} bytes)")
    if (width, height) != (1024, 1024):
        print("Warning: the bounty asks for a 1024x1024 image.")
    print("A friendly robot, covered in flour, holding its lopsided sourdough loaf.")
    print("Baked with enthusiasm; geometry was optional.")


if __name__ == "__main__":
    main()
